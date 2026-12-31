"""Governance-adjacent gate for error-compensation entries (v3.0.0).

Original stdlib-only validator, no network, no writes. Ideas only, in
original wording; no upstream code or text copied.

License: Apache-2.0 for this code; CC BY 4.0 for accompanying texts.
Attribution: KingDarkMN 🧛 — required when reusing.
Published with decision-maker approval after proportional review;
optional — nothing installs or runs it automatically.

IMPORTANT — shape, not truth (بوابة شكل لا صدق): this gate checks the
*shape* of an entry (fields, enums, formats, internal consistency,
quorum arithmetic). It cannot verify that statements are true, that a
named reviewer really reviewed, that a license claim matches the
upstream LICENSE file, or that evidence text describes real work.
Truth still requires human review and source verification.

Structured fields (wave-2):
- ``decision``: {"value": approved|rejected|pending, "text": str,
  "by": identity str, "date": ISO date}. Replaces free-text opinion.
- ``inspection``: each of content/source/license/test is
  {"status": inspected|not_yet_inspected, "evidence": str}.
- ``license``: {"id": known identifier} or {"idea_only": true,
  "stated": text}. Restricted/unknown licenses pass only as idea-only.
- ``review_slices``: [{"name": str, "result": pass|fail|pending}] —
  named slices with results, never a bare count. ``reviewers`` (int)
  must equal the number of distinct passing slices.
- ``owner``: responsible user who owns the entry; the allowlist
  approver and the severity approver must differ from the owner, and
  the severity classifier must differ from its approver
  (``severity_review``: {"classified_by", "approved_by"}).
- ``source``: https URL, dotted non-IP host, no embedded credentials,
  no misleading "@", no backslash.
- NaN/Infinity anywhere (including JSON constants) is rejected.
Wave-3: restricted-license matching strips zero-width/format
characters and also matches glued forms (``BUSL1.1``, ``CC-BY-NC4.0``,
``allrightsreserved``, glued Arabic) beside a known identifier, with
no false positive on "MIT not unknown" or "Nonetheless MIT".
``validate``/``validate_json`` never raise: depth/size/node limits
(MAX_DEPTH/MAX_NODES/MAX_TEXT_CHARS/MAX_JSON_CHARS), an iterative
scan (no recursion), cycle detection, and RecursionError capture.

Severity (الخطورة): critical/high/medium/low. Quorum by severity
applies to public approval AND to every final status
(verified/compensated/excluded_after_king_opinion/approved_public):
critical/high 11, medium 5, low 3 passing named slices; any failing
slice blocks final/public. Non-final entries need >=1 passing slice.

Fingerprint (البصمة): SHA-256 hex (64 lowercase hex) over the entry
body without ``hash``, canonical JSON (sort_keys, ensure_ascii=False,
separators=(",", ":"), allow_nan=False), UTF-8. ``prev_hash`` chains
entries; first entry uses GENESIS_PREV_HASH (64 zeros).
"""
import datetime
import hashlib
import itertools
import ipaddress
import json
import math
import re
from urllib.parse import urlparse

VERSION = "3.0.0"

GENESIS_PREV_HASH = "0" * 64
MAX_DEPTH = 64
MAX_NODES = 20000
MAX_TEXT_CHARS = 1000000
MAX_JSON_CHARS = 1000000
SEVERITIES = {"critical", "high", "medium", "low"}
ALLOWED_STATUSES = {
    "pending_king_opinion", "draft_local", "in_review", "recorded",
    "compensated", "reported", "verified", "approved_public",
    "excluded_after_king_opinion",
}
FINAL_STATUSES = {"verified", "compensated", "approved_public",
                  "excluded_after_king_opinion"}
DECISION_VALUES = {"approved", "rejected", "pending"}
INSPECTION_VALUES = {"inspected", "not_yet_inspected"}
SLICE_RESULTS = {"pass", "fail", "pending"}
REQUIRED_REVIEWERS = {"critical": 11, "high": 11, "medium": 5, "low": 3}
REQUIRED = ("id", "error", "severity", "impact", "owner", "allowlist",
            "rollback_plan", "source", "license", "numerator",
            "denominator", "reviewers", "review_slices", "status",
            "prev_hash", "inspection", "decision", "severity_review")
INSPECTION_KEYS = ("content", "source", "license", "test")
# Known license identifiers (canonical spelling). Anything else must be
# idea-only. Restricted identifiers are deliberately absent.
KNOWN_LICENSES = {
    "MIT", "MIT-0", "Apache-2.0", "BSD-1-Clause", "BSD-2-Clause",
    "BSD-3-Clause", "ISC", "0BSD", "Unlicense", "CC0-1.0",
    "CC-BY-4.0", "CC-BY-SA-4.0", "GPL-2.0", "GPL-2.0-only",
    "GPL-2.0-or-later", "GPL-3.0", "GPL-3.0-only", "GPL-3.0-or-later",
    "LGPL-2.1", "LGPL-2.1-only", "LGPL-2.1-or-later", "LGPL-3.0",
    "LGPL-3.0-only", "LGPL-3.0-or-later", "AGPL-3.0", "AGPL-3.0-only",
    "AGPL-3.0-or-later", "MPL-2.0", "EPL-1.0", "EPL-2.0", "EUPL-1.2",
    "PSF-2.0", "Python-2.0", "Zlib", "BSL-1.0", "Artistic-2.0",
    "Unicode-DFS-2016", "OFL-1.1",
}
_LICENSE_ALIASES = {
    "apache2": "Apache-2.0", "apache-2": "Apache-2.0",
    "apache license 2.0": "Apache-2.0", "bsd-3": "BSD-3-Clause",
    "bsd3": "BSD-3-Clause", "bsd-2": "BSD-2-Clause",
    "gpl-3": "GPL-3.0", "gplv3": "GPL-3.0", "gpl-2": "GPL-2.0",
    "lgpl-3": "LGPL-3.0", "lgplv3": "LGPL-3.0",
    "cc-by-4": "CC-BY-4.0", "cc by 4.0": "CC-BY-4.0",
}
# Restricted/unknown markers, matched after normalization (lowercase,
# Arabic diacritics/tatweel stripped, punctuation/separators unified).
_RESTRICTED_EN = (
    "busl", "business source license", "noncommercial", "non-commercial",
    "no derivatives", "no-derivatives", "all rights reserved",
    "rights reserved", "proprietary", "closed source", "closed-source",
    "closed", "no license", "no-license", "license none", "none",
    "unlicensed", "unknown", "not open source",
)
_RESTRICTED_AR = ("حقوق محفوظة", "جميع الحقوق محفوظة", "غير موثق",
                  "مجهول", "غير مرخص", "لا ترخيص", "غير تجاري",
                  "ممنوع الاشتقاق", "مغلق المصدر", "مغلق")
# Glued spellings (separators/spaces removed) of distinctive markers.
# Deliberately absent: bare "none"/"closed" substrings, which would
# false-positive on "Nonetheless"/"enclosed"; those two are matched
# as whole tokens or glued to a known identifier token instead.
_RESTRICTED_SQUASHED = (
    "businesssourcelicense", "noncommercial", "noderivatives",
    "allrightsreserved", "rightsreserved", "proprietary",
    "closedsource", "nolicense", "licensenone", "nonelicense",
    "unlicensed", "unknown", "notopensource",
    "حقوقمحفوظة", "جميعالحقوقمحفوظة", "غيرموثق", "غيرمرخص",
    "لاترخيص", "غيرتجاري", "ممنوعالاشتقاق", "مغلقالمصدر", "مجهول",
)
# Zero-width / bidi / format characters: stripped before any matching
# so "B\u200bUSL-1.1" and "unk\u200bnown" cannot slip past.
_FORMAT_RE = re.compile(
    "[\u00ad\u061c\u180e\u200b-\u200f\u202a-\u202e"
    "\u2060-\u2064\u2066-\u2069\ufeff]")
_SHA256_RE = re.compile(r"[0-9a-f]{64}\Z")
_HOST_RE = re.compile(
    r"[a-z0-9]([a-z0-9-]*[a-z0-9])?(\.[a-z0-9]([a-z0-9-]*[a-z0-9])?)+\Z")
_AR_MARKS = re.compile(r"[ً-ٰٟـ]")


def _strip_format(text):
    return _FORMAT_RE.sub("", text)


def _norm(value):
    """Normalize a token: strip, lower, strip Arabic marks, unify seps."""
    if not isinstance(value, str):
        return None
    text = _AR_MARKS.sub("", _strip_format(value).strip().lower())
    text = re.sub(r"[\s\-/]+", "_", text)
    return re.sub(r"_+", "_", text).strip("_")


def _norm_text(value):
    """Normalize free text for marker search: marks/punctuation/seps."""
    text = _AR_MARKS.sub("", _strip_format(value).lower())
    text = re.sub(r"(?:[^\w؀-ۿ]|_)+", " ", text, flags=re.UNICODE)
    return re.sub(r"\s+", " ", text).strip()


def _identity(value):
    return _norm_text(value) if isinstance(value, str) else ""


def entry_hash(entry):
    body = {k: v for k, v in entry.items() if k != "hash"}
    return hashlib.sha256(json.dumps(
        body, ensure_ascii=False, sort_keys=True,
        separators=(",", ":"), allow_nan=False).encode("utf-8")).hexdigest()


def _scan_entry(root):
    """Iterative bounded scan; return a problem code or None.

    No recursion: explicit iterator stack, ancestor-set cycle
    detection (shared sub-objects that are not ancestors are fine),
    depth/node/total-text limits, NaN/Infinity detection. Work is
    bounded by MAX_NODES pops even for cyclic or shared structures.
    """
    nodes = 0
    chars = 0
    active = set()
    stack = [(iter((root,)), 0, None)]
    while stack:
        iterator, depth, container_id = stack[-1]
        try:
            value = next(iterator)
        except StopIteration:
            stack.pop()
            if container_id is not None:
                active.discard(container_id)
            continue
        nodes += 1
        if nodes > MAX_NODES:
            return "entry:too-large"
        if depth > MAX_DEPTH:
            return "entry:too-deep"
        if isinstance(value, str):
            chars += len(value)
            if chars > MAX_TEXT_CHARS:
                return "entry:too-large"
            continue
        if isinstance(value, float):
            if math.isnan(value) or math.isinf(value):
                return "entry:nan-or-infinity"
            continue
        if isinstance(value, dict):
            children = itertools.chain(value.keys(), value.values())
        elif isinstance(value, (list, tuple, set, frozenset)):
            children = iter(value)
        else:
            continue
        if id(value) in active:
            return "entry:cyclic"
        active.add(id(value))
        stack.append((children, depth + 1, id(value)))
    return None


def _has_nan(value):
    """Iterative, bounded NaN/Infinity check (never recurses/raises)."""
    return _scan_entry(value) == "entry:nan-or-infinity"


def _is_https_url(value):
    if not isinstance(value, str) or not value.strip():
        return False
    if any(c.isspace() for c in value) or "\\" in value \
            or _FORMAT_RE.search(value):
        return False
    try:
        parsed = urlparse(value)
        host = parsed.hostname
        _ = parsed.port
    except ValueError:
        return False
    if parsed.scheme != "https" or not host:
        return False
    # Embedded credentials / misleading "@" (userinfo, or @ before path).
    if parsed.username or parsed.password or "@" in parsed.netloc:
        return False
    if "%40" in parsed.netloc.lower():
        return False
    # IP hosts (v4/v6, incl. bracketed) are rejected: named host only.
    try:
        ipaddress.ip_address(host)
        return False
    except ValueError:
        pass
    if not _HOST_RE.fullmatch(host):
        return False
    tld = host.rsplit(".", 1)[-1]
    return tld.isalpha() and len(tld) >= 2


def _nonempty_str(value):
    return isinstance(value, str) and bool(_strip_format(value).strip())


def _canonical_license(raw):
    if not _nonempty_str(raw):
        return None
    text = _strip_format(raw).strip()
    for known in KNOWN_LICENSES:
        if text.lower() == known.lower():
            return known
    key = re.sub(r"[\s_]+", " ", text.lower()).strip()
    if key in _LICENSE_ALIASES:
        return _LICENSE_ALIASES[key]
    squashed = re.sub(r"[\s_\-]+", "-", text.lower())
    for known in KNOWN_LICENSES:
        if squashed == known.lower():
            return known
    return None


def _restricted_license(text):
    """True if normalized text carries a restricted/unknown marker.

    Zero-width/format characters are stripped and glued spellings
    (separators/spaces removed) are matched, so "BUSL1.1",
    "CC-BY-NC4.0", "allrightsreserved" and glued Arabic cannot hide
    beside a known identifier. Negated mentions are not false
    positives: "MIT (not unknown)", "not proprietary", "ليس مجهولًا"
    do not count; neither do "Nonetheless MIT" (token "nonetheless"
    is not "none") or "enclosed" (not the token "closed").
    """
    if not isinstance(text, str):
        return False
    norm = _norm_text(text)
    norm = re.sub(
        r"\bnot\s+(unknown|proprietary|closed|unlicensed|"
        r"noncommercial)\b", " ", norm)
    norm = re.sub(r"(ليس|ليست)\s+(مجهول|غير موثق|مغلق)", " ", norm)
    norm = re.sub(r"\s+", " ", norm).strip()
    padded = f" {norm} "
    for marker in _RESTRICTED_EN + _RESTRICTED_AR:
        m = _norm_text(marker)
        if f" {m} " in padded or norm == m:
            return True
    tokens = norm.split()
    # CC-BY-NC / CC-BY-ND element tokens, any separator spelling,
    # including glued version digits ("nc4" from "NC4.0").
    if any(re.fullmatch(r"(nc|nd)\d*", t) for t in tokens):
        return True
    # "closed"/"none" glued to a known identifier as one token.
    if any(t in ("mitclosed", "closedmit", "mitnone", "nonemit")
           or t.startswith("mitclosed") or t.endswith("closedmit")
           for t in tokens):
        return True
    # Glued form: separators/spaces removed entirely.
    squashed = norm.replace(" ", "")
    for negated in ("notunknown", "notproprietary", "notclosed",
                    "notunlicensed", "notnoncommercial",
                    "ليسمجهول", "ليستغيرموثق", "ليسغيرموثق",
                    "ليسمغلق"):
        squashed = squashed.replace(negated, "")
    if any(marker in squashed for marker in _RESTRICTED_SQUASHED):
        return True
    if re.search(r"ccby(nc|nd)", squashed):
        return True
    # BUSL glued to its version ("busl11") or to "license"; the
    # lookahead keeps ordinary words like "busload" out.
    if re.search(r"busl(?=\d|$|license|licence)", squashed):
        return True
    return False


def _license_extra_texts(license_obj):
    """Strings in a license object besides ``id``/``idea_only``.

    A restricted marker hiding in ``stated`` or any extra field
    beside a known identifier still counts. Iterative and bounded.
    """
    texts = []
    stack = [(key, value) for key, value in license_obj.items()
             if key not in ("id", "idea_only")]
    seen = 0
    while stack and seen < 200:
        key, value = stack.pop()
        seen += 1
        if isinstance(key, str) and key not in ("stated",):
            texts.append(key)
        if isinstance(value, str):
            texts.append(value)
        elif isinstance(value, dict):
            stack.extend(value.items())
        elif isinstance(value, (list, tuple)):
            stack.extend((None, item) for item in value)
    return texts


def _valid_date(value):
    if not _nonempty_str(value):
        return False
    try:
        day = datetime.date.fromisoformat(value.strip()[:10])
    except ValueError:
        return False
    if len(value.strip()) > 10:
        try:
            datetime.datetime.fromisoformat(
                value.strip().replace("Z", "+00:00"))
        except ValueError:
            return False
    return day <= datetime.datetime.now(datetime.timezone.utc).date()


def _validate_impl(entry, *, public=False):
    if type(entry) is not dict:
        return ["entry:not-a-dict"]
    scan_problem = _scan_entry(entry)
    if scan_problem:
        return [scan_problem]
    problems = []
    for field in REQUIRED:
        if field not in entry or entry[field] in ("", None, [], {}):
            problems.append(f"missing:{field}")
    if problems:
        return problems

    for field in ("id", "error", "impact", "owner"):
        if not _nonempty_str(entry[field]):
            problems.append(f"field:not-a-string:{field}")
    owner = _identity(entry.get("owner"))

    severity = _norm(entry["severity"])
    if severity not in SEVERITIES:
        problems.append("severity:unknown")

    # Independent approved severity classification.
    sev_review = entry["severity_review"]
    if type(sev_review) is not dict:
        problems.append("severity:review-not-a-dict")
    else:
        classifier = _identity(sev_review.get("classified_by"))
        approver = _identity(sev_review.get("approved_by"))
        if not classifier or not approver:
            problems.append("severity:review-identity-missing")
        elif classifier == approver:
            problems.append("severity:review-not-independent")
        elif approver == owner:
            problems.append("severity:approver-is-owner")

    status = _norm(entry["status"])
    if status not in ALLOWED_STATUSES:
        problems.append("status:not-allowlisted")
    is_public = bool(public) or status == "approved_public"
    is_final = status in FINAL_STATUSES or is_public

    # Structured decision: enum + text + identity + date.
    decision = entry["decision"]
    decision_value = None
    if type(decision) is not dict:
        problems.append("decision:not-a-dict")
    else:
        decision_value = _norm(decision.get("value"))
        if decision_value not in DECISION_VALUES:
            problems.append("decision:value-not-allowlisted")
        if not _nonempty_str(decision.get("text")):
            problems.append("decision:text-missing")
        if not _nonempty_str(decision.get("by")):
            problems.append("decision:identity-missing")
        elif is_final and _identity(decision.get("by")) == owner:
            problems.append("decision:by-is-owner")
        if not _valid_date(decision.get("date")):
            problems.append("decision:date-invalid")
    if is_public and decision_value != "approved":
        problems.append("decision:approved-required-for-public")
    if status == "excluded_after_king_opinion" and decision_value != "approved":
        problems.append("decision:approved-required-for-exclusion")
    if status in ("verified", "compensated") and decision_value != "approved":
        problems.append("decision:approved-required-for-final")
    if decision_value == "rejected" and status not in (
            "pending_king_opinion", "draft_local"):
        problems.append("decision:rejected-status-conflict")

    # G1 allowlist, approved by someone other than the entry owner.
    allowlist = entry["allowlist"]
    if type(allowlist) is not list:
        problems.append("g1:allowlist-not-a-list")
    elif any(not _nonempty_str(item) for item in allowlist):
        problems.append("g1:allowlist-item-invalid")
    allowlist_approver = entry.get("allowlist_approved_by")
    if is_final and not _nonempty_str(allowlist_approver):
        problems.append("g1:allowlist-approver-required")
    elif _nonempty_str(allowlist_approver) and \
            _identity(allowlist_approver) == owner:
        problems.append("g1:allowlist-approver-is-owner")

    if not isinstance(entry["rollback_plan"], str):
        problems.append("field:not-a-string:rollback_plan")
    elif len(entry["rollback_plan"].strip()) < 10:
        problems.append("g2:rollback-plan-too-thin")

    if not _is_https_url(entry["source"]):
        problems.append("g3:source-not-https-url")

    # License: known identifier, or idea-only. Restricted/unknown text
    # passes only under idea_only.
    license_obj = entry["license"]
    if type(license_obj) is not dict:
        problems.append("license:not-a-dict")
    else:
        idea_only = license_obj.get("idea_only", False)
        if type(idea_only) is not bool:
            problems.append("license:idea-only-not-bool")
            idea_only = False
        stated = license_obj.get("stated", "")
        if stated and not isinstance(stated, str):
            problems.append("license:stated-not-a-string")
            stated = ""
        lic_id = license_obj.get("id")
        if idea_only:
            if not _nonempty_str(stated) and not _nonempty_str(lic_id):
                problems.append("license:idea-only-needs-stated-text")
        elif any(_restricted_license(t)
                 for t in _license_extra_texts(license_obj)):
            # Restricted/unknown marker in stated or any extra field,
            # glued or zero-width-obfuscated, beside a known id.
            problems.append("license:restricted-without-idea-only")
        elif lic_id is not None:
            if _canonical_license(lic_id) is None:
                problems.append("license:unknown-identifier")
        elif _nonempty_str(stated):
            if _canonical_license(stated) is None:
                problems.append("license:unknown-identifier")
        else:
            problems.append("license:missing-id-or-idea-only")

    numerator, denominator = entry["numerator"], entry["denominator"]
    if type(numerator) is not int or type(denominator) is not int:
        problems.append("g3:counts-not-int")
    elif not (0 <= numerator <= denominator and denominator > 0):
        problems.append("g3:counts-without-valid-denominator")

    # Inspection: enum + evidence per slot.
    inspection = entry["inspection"]
    uninspected = False
    if type(inspection) is not dict:
        problems.append("inspection:not-a-dict")
    else:
        for key in INSPECTION_KEYS:
            slot = inspection.get(key)
            if slot is None:
                problems.append(f"inspection:missing:{key}")
            elif type(slot) is not dict:
                problems.append(f"inspection:not-a-dict:{key}")
            else:
                value = _norm(slot.get("status"))
                if value not in INSPECTION_VALUES:
                    problems.append(f"inspection:value-not-allowlisted:{key}")
                elif value == "not_yet_inspected":
                    uninspected = True
                if not _nonempty_str(slot.get("evidence")):
                    problems.append(f"inspection:evidence-missing:{key}")
        if uninspected and (is_final or status not in
                            ("pending_king_opinion", "draft_local")):
            problems.append("inspection:uninspected-not-pending")

    # G5 named review slices with results; quorum by severity for
    # public approval and every final status.
    slices = entry["review_slices"]
    passing = 0
    failing = 0
    if type(slices) is not list:
        problems.append("g5:slices-not-a-list")
    else:
        names = []
        for item in slices:
            if type(item) is not dict or not _nonempty_str(item.get("name")):
                problems.append("g5:slice-name-missing")
                continue
            result = _norm(item.get("result"))
            if result not in SLICE_RESULTS:
                problems.append("g5:slice-result-not-allowlisted")
                continue
            names.append(_identity(item["name"]))
            if result == "pass":
                passing += 1
            elif result == "fail":
                failing += 1
        if len(names) != len(set(names)):
            problems.append("g5:slice-names-duplicated")
            passing = len({n for n, item in zip(names, slices)
                           if type(item) is dict
                           and _norm(item.get("result")) == "pass"})
    reviewers = entry["reviewers"]
    if type(reviewers) is not int:
        problems.append("g5:reviewers-not-int")
    elif reviewers != passing:
        problems.append("g5:reviewers-mismatch-passing-slices")
    if failing and is_final:
        problems.append("g5:failing-slice-blocks-final")
    if is_final:
        required = REQUIRED_REVIEWERS.get(severity, 11)
        if passing < required:
            problems.append(f"g5:final-needs-{required}-passing-slices")
    elif passing < 1:
        problems.append("g5:reviewers-below-1")

    if not (isinstance(entry["prev_hash"], str)
            and _SHA256_RE.fullmatch(entry["prev_hash"])):
        problems.append("g3:prev-hash-not-sha256")
    entry_digest = entry.get("hash")
    if entry_digest is None:
        problems.append("g3:audit-hash-missing")
    elif not (isinstance(entry_digest, str)
              and _SHA256_RE.fullmatch(entry_digest)):
        problems.append("g3:audit-hash-not-sha256")
    else:
        try:
            actual = entry_hash(entry)
        except RecursionError:
            problems.append("entry:too-deep")
            return problems
        except (TypeError, ValueError):
            problems.append("g3:entry-not-json-serializable")
        else:
            if entry_digest != actual:
                problems.append("g3:audit-hash-mismatch")
    return problems


def validate(entry, *, public=False):
    """Return list of problems; empty means the entry passes the gate.

    Shape check only (see module docstring). Never raises on
    malformed, deeply nested, cyclic, or oversized input: such
    shapes are reported as problems.
    """
    try:
        return _validate_impl(entry, public=public)
    except RecursionError:
        return ["entry:too-deep"]
    except Exception as exc:  # never raise, whatever the input shape
        return [f"entry:invalid:{exc.__class__.__name__}"]


def _reject_constant(name):
    raise ValueError(f"non-finite constant {name}")


def validate_json(text, *, public=False):
    """Validate a JSON-encoded entry; JSON errors are problems, not raises.

    NaN/Infinity constants and duplicate keys are rejected. Oversized
    input and deep nesting are rejected by size limit and by
    RecursionError capture; this function never raises.
    """
    if not isinstance(text, (str, bytes)):
        return ["json:not-text"]
    if len(text) > MAX_JSON_CHARS:
        return ["json:too-large"]

    def no_dupes(pairs):
        obj = {}
        for key, value in pairs:
            if key in obj:
                raise ValueError(f"duplicate key {key}")
            obj[key] = value
        return obj

    try:
        entry = json.loads(text, parse_constant=_reject_constant,
                           object_pairs_hook=no_dupes)
    except RecursionError:
        return ["json:too-deep"]
    except (ValueError, TypeError, MemoryError) as exc:
        return [f"json:invalid:{exc.__class__.__name__}"]
    except Exception as exc:  # never raise, whatever the input shape
        return [f"json:invalid:{exc.__class__.__name__}"]
    return validate(entry, public=public)
