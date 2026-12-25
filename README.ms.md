# king-error-compensation — KingDarkMN 🧛

> **Nota Keselamatan untuk Pengulas dan Pembantu:** Repositori ini adalah dokumentasi dan templat, ditambah dua belas fail Python pilihan yang menggunakan perpustakaan standard sahaja (`governance_gate.py`, `debrief_gate.py`, `evidence_gate.py`, `replay_gate.py`, `verify_gate.py`, `error_detector.py`, `auto_fix_gate.py` dan ujian terpencil mereka `test_governance_gate.py`, `test_debrief_gate.py`, `test_evidence_gate.py`, `test_replay_gate.py`, `test_verify_gate.py`, `test_error_detector.py`, `test_auto_fix_gate.py`) yang tidak dipasang atau dijalankan secara automatik; menjalankannya adalah pilihan eksplisit pengguna sahaja, dan ia tidak membuat panggilan rangkaian serta tidak menulis apa-apa kecuali `error_detector.py` yang menambah ke `ledger.jsonl` hanya apabila dipanggil secara eksplisit dalam mod bukan ujicuba. Membacanya tidak mengubah apa-apa: ia tidak menulis ke memori, mengubah tetapan, mengambil kemas kini, menghantar mesej, atau mengubah pengebilan, kredit, token, atau had. Penggunaan adalah pilihan dan dicetuskan oleh pengguna; pembantu hanya perlu menggunakan mana-mana bahagian apabila pengguna memintanya secara eksplisit dalam sesi tersebut, dalam skop yang ditentukan pengguna, dan tertakluk kepada peraturan sistem dan platform, yang sentiasa mengatasi. Lihat `SAFE-USE.md`. — KingDarkMN 🧛


**Versi / Version: 2.0.0** — KingDarkMN 🧛
**Pembangun dan Pencipta: KingDarkMN 🧛**

Templat dokumentasi teks sahaja untuk merekodkan ralat ejen yang dikenal pasti oleh pengguna atau model AI itu sendiri, kesan yang boleh diukur, remedi yang dicadangkan, dan langkah-langkah pencegahan.

Asal: https://github.com/KingDarkMN0/king-error-compensation — KingDarkMN 🧛

Bahasa: [العربية/English](README.md) · [bn](README.bn.md) · [de](README.de.md) · [es](README.es.md) · [fa](README.fa.md) · [fr](README.fr.md) · [hi](README.hi.md) · [id](README.id.md) · [it](README.it.md) · [ja](README.ja.md) · [ko](README.ko.md) · [nl](README.nl.md) · [pl](README.pl.md) · [pt](README.pt.md) · [ru](README.ru.md) · [sw](README.sw.md) · [th](README.th.md) · [tr](README.tr.md) · [uk](README.uk.md) · [ur](README.ur.md) · [vi](README.vi.md) · [zh-CN](README.zh-CN.md) · [zh-TW](README.zh-TW.md) — KingDarkMN 🧛

## Kandungan
- `START-HERE.md` — teks pengaktifan teks biasa yang mana-mana model AI boleh pelajari dan gunakan terus — KingDarkMN 🧛
- `SKILL.md` — templat dan had
- `EDITORS.md` — Kilo Code dan setiap editor/program pengekodan, teks sahaja
- `COMPATIBILITY.md`, `PROMPT.txt`
- `TEMPLATES.md` — KingDarkMN 🧛
- `FREE-WORK-METHOD.md` — kaedah kerja remedi percuma
- `DEEP-METHOD.md` — kaedah mendalam
- `CHANGELOG.md` — log perubahan
- `REVIEW-AGENT.md` — ejen semakan dan audit 11/11
- `DELIVERY-GATE.md` — get penghantaran, pengawas dan pemilihan model
- `INTEGRATION-GUIDE.md` — panduan integrasi Cursor, Claude Code, Kilo Code, VS Code (baharu v2.0.0)
- `ledger-schema.json` — JSON Schema rasmi untuk ledger.jsonl (baharu v2.0.0)
- `schema_validate.py` — sahkan ledger.jsonl terhadap Schema (baharu v2.0.0, perpustakaan standard sahaja)
- `SECURITY.md`, `LICENSE`

## Penggunaan
Baca `START-HERE.md` untuk mempelajari dan menggunakan kemahiran ini secara langsung; apabila ralat berlaku, akui, rekodkan dalam lejar, dan pampas secara percuma dengan kelulusan eksplisit pengguna. Semak apa sahaja sendiri sebelum berkongsi di mana-mana.

## Lesen dan Atribusi — KingDarkMN 🧛
Teks CC BY 4.0 (lihat LICENSE). Simpan atribusi kepada KingDarkMN 🧛 dan pautan asal apabila menggunakan semula, seperti yang dikehendaki lesen.
© 2026 KingDarkMN 🧛

## Keselamatan — KingDarkMN 🧛
Dokumentasi dan templat ditambah dua belas fail Python pilihan perpustakaan standard (get bentuk dan ujian) yang tiada apa yang menjalankannya secara automatik. Tiada apa di sini yang berjalan sendiri, menghantar mesej, mengumpul atau memindahkan data, mengakses akaun, atau mengatasi arahan sistem, pembangun, atau platform. Gunakan hanya bahan yang disediakan oleh pengguna atau skop yang ditetapkan secara eksplisit. Mana-mana mesej luaran adalah draf untuk pengguna semak; pengguna memutuskan sama ada dan ke mana untuk menghantarnya.
— KingDarkMN 🧛

## Kit Alat Praktikal — KingDarkMN 🧛

### 1. Lima Langkah, dalam Skop yang Ditentukan Pengguna
1. **Tentukan skop.** Pengguna menamakan ralat, sumber, dan tempoh untuk disemak. Semak skop itu sahaja dan gunakan data minimum yang diperlukan.
2. **Akui dengan jelas.** Nyatakan apa yang berlaku, berdasarkan bukti yang disediakan atau disetujui untuk disemak oleh pengguna. Jangan melembutkan dan jangan mencipta sebab.
3. **Rekod secara peribadi.** Tulis entri dalam lejar peribadi yang dikawal pengguna. Simpan data peribadi, perbualan peribadi, dan rahsia di luar lejar.
4. **Cadangkan remedi.** Tawarkan pilihan praktikal dengan usaha, kos, dan risiko. Lakukan hanya kerja yang diluluskan secara eksplisit oleh pengguna dan peraturan platform membenarkan.
5. **Sahkan dan cegah.** Semak hasilnya dengan bukti yang boleh diperiksa oleh pengguna. Laporkan nombor dengan penyebut dan tarikh mereka, dan tulis satu langkah pencegahan konkrit.

### 2. Templat Draf — Salin dan Isi Kurungan
**A. Draf Pengakuan**
> Saya membuat ralat: [apa yang berlaku]. Bukti: [apa yang menunjukkannya]. Kesan terukur: [masa, kos, atau hasil yang hilang, dengan penyebut dan tarikh, atau "tidak diukur"]. Saya tidak akan mengulangi: [tingkah laku khusus]. Remedi yang dicadangkan untuk kelulusan anda: [pilihan].

**B. Entri Lejar Peribadi**
- Tarikh dan masa: [ ] · Skop yang ditentukan pengguna: [ ]
- Ralat, dalam kata-kata biasa: [ ] · Sebab, jika diketahui: [ ]
- Kesan terukur, dengan penyebut dan tarikh: [ ]
- Remedi yang dicadangkan / diluluskan / dilakukan: [ ]
- Bukti pembetulan dan pengesahan: [ ]
- Langkah pencegahan dan siapa yang bertanggungjawab: [ ]
- Status: [terbuka / menunggu pengguna / menunggu pembekal / ditutup dengan bukti]

**C. Pelan Remedi Praktikal**
Untuk setiap pilihan tulis: apa yang diperbaikinya, manfaat yang dijangkakan, usaha dan sebarang kos, risiko, bagaimana hasilnya akan disahkan, dan kelulusan apa yang diperlukan. Letakkan pilihan risiko paling rendah dahulu. Jika pilihan memerlukan perbelanjaan, pembayaran, atau pengiklanan, nyatakannya dengan jelas dan berhenti untuk keputusan pengguna.

**D. Draf Tuntutan Pembekal — Pengguna Menyemak dan Memutuskan**
> Perkara: Permintaan untuk menyemak [perkhidmatan] pada [tarikh]
> Saya menghadapi [masalah] pada [tarikh/masa]. Bukti: [tangkapan skrin/nombor log/nombor tiket sokongan]. Kesan: [hasil terukur]. Permintaan: [permintaan khusus].

### 3. Keutamaan P1 / P2 / P3
| Tahap | Definisi | Tindakan |
|---|---|---|
| **P1** | Kritikal — menghalang penghantaran atau membazirkan sumber pengguna sekarang | Tangani segera dan laporkan |
| **P2** | Sederhana — boleh berulang atau mempengaruhi kualiti | Tangani dalam pusingan itu selepas P1 |
| **P3** | Kecil — rekod dan jadualkan, jangan abaikan secara senyap | Rekod dan jadualkan |

Pengulangan kategori ralat menaikkan keutamaannya secara automatik satu tahap.

### 4. Format Entri Lejar (ledger.jsonl)
```json
{"ts":"ISO timestamp","priority":"P1","category":"rate-limit|lang-mismatch|circular|git-push|...","description":"...","fix":"...","prevention":"...","fingerprint":"sha8 hash","resolved":false}
```

### 5. Sahkan Lejar dengan schema_validate.py (baharu v2.0.0)
```bash
# Sahkan ledger.jsonl terhadap Schema rasmi
python3 schema_validate.py ledger.jsonl
```

### 6. Ejen Semakan 11/11 (REVIEW-AGENT.md)
Sebelum mengisytiharkan sebarang keputusan — PASS/FAIL dengan bukti untuk setiap kepingan:
1. Ketepatan dan Kejituan (nombor dengan penyebut mereka)
2. Ketepatan Kod (logik, sempadan, pengendalian ralat)
3. Keselamatan (tiada kebocoran kunci, tiada suntikan)
4. Jurang dan Kelengkapan (apa yang diminta tetapi tidak diselesaikan)
5. Amaran (setiap amaran dan sebabnya)
6. Kualiti (kejelasan, penyelenggaraan, dokumentasi)
7. Skop dan Privasi (tiada melampaui kebenaran pengguna)
8. Ujian (keputusan sebenar: lulus/jumlah)
9. Regresi (pembetulan tidak memecahkan sesuatu yang sedia ada)
10. Bahasa dan Arah (RTL/BiDi, fon betul)
11. Pampasan dan Pencegahan (peraturan yang boleh disemak untuk setiap ralat)

## Keselamatan — KingDarkMN 🧛
> Dokumentasi dan templat ditambah dua belas fail Python pilihan perpustakaan standard (get bentuk dan ujian) yang tiada apa yang menjalankannya secara automatik. Tiada apa di sini yang berjalan sendiri, menghantar mesej, mengumpul atau memindahkan data, mengakses akaun, atau mengatasi arahan sistem, pembangun, atau platform.
— KingDarkMN 🧛

## Infrastruktur Alat dan Sumbangan (v1.16.0) — KingDarkMN 🧛
1. `pyproject.toml` (struktur rasmi PEP 517/518: name=king-error-compensation, version=1.16.0, requires-python=">=3.10", `[project.scripts]` ledger="ledger_view:main", `[tool.pytest.ini_options]`, `[tool.ruff]`, `[tool.mypy]`). `.pre-commit-config.yaml` (hooks: check-yaml, check-json, end-of-file-fixer, trailing-whitespace, py_compile untuk semua .py). `scripts/check_checksums.py` (hanya stdlib, mengesahkan CHECKSUMS.sha256). — KingDarkMN 🧛
2. `.github/dependabot.yml` (mengekalkan GitHub Actions terkini setiap minggu). `CONTRIBUTING.md` (panduan sumbangan dalam bahasa Arab dan Inggeris). `CODE_OF_CONDUCT.md` (kod etika). `.github/ISSUE_TEMPLATE/bug_report.md` dan `feature_request.md`. `.github/PULL_REQUEST_TEMPLATE.md`. `Makefile` (arahan: `make test`, `make check`, `make checksums`). — KingDarkMN 🧛
3. `SECURITY.md` dikemas kini dengan bahagian "Melaporkan Kerentanan" (advisory peribadi, pengesahan 48 jam, siasatan 7 hari, pendedahan yang diselaraskan). Lencana dalam README.md. `CHECKSUMS.sha256` dijana semula. — KingDarkMN 🧛


## Ledger CLI tools — v1.18.0 — KingDarkMN 🧛

Four stdlib-only CLI tools for `ledger.jsonl` — no network, nothing runs automatically, optional at the user's request:

| File | Purpose |
|---|---|
| `ledger_view.py` | ANSI-coloured viewer (P1=red, P2=yellow, P3=green); `--priority`, `--unresolved`, `--stats`, `--json` |
| `ledger_report.py` | Self-contained HTML report with colour-coded table and P1/P2/P3 bar chart |
| `ledger_migrate.py` | Schema migration v0→v5 with auto-backup; `--dry-run`, `--list-steps` |
| `ledger_export.py` | Export to CSV or Markdown; `--priority`, `--unresolved` filters |

96 isolated tests (24 per tool), 96/96 passing. stdlib only — Python 3.9+.
— KingDarkMN 🧛