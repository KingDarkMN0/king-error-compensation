# Vaardigheid voor Compensatie-audit — Compensation Audit Skill

**Ontwikkelaar en maker: KingDarkMN 🧛**

Een vaardigheid, commando's, een volledige prompt en een foutenregister-tool om elke agentfout onmiddellijk vast te leggen, praktisch direct te compenseren, herhaling te voorkomen en financiële en middelencompensatie te eisen van het oprichtende bedrijf. Geldt voor alle fouten van modellen en agenten van elk oprichtend bedrijf, zonder uitzondering.

> Originele repository: https://github.com/KingDarkMN0/king-error-compensation — KingDarkMN 🧛

## Inhoud

| Bestand | Beschrijving |
|---|---|
| `SKILL.md` | De vaardigheid: wanneer gebruiken, zes stappen, grenzen, voorbeeld |
| `commands/audit-all.md` | Commando `/audit-all`: volledige audit sinds accountaanmaak |
| `commands/log-error.md` | Commando `/log-error`: nieuwe fout vastleggen en direct compenseren |
| `commands/compensation-letter.md` | Commando `/compensation-letter`: compensatiebrief aan het oprichtende bedrijf |
| `prompts/full-prompt-ar.md` | Volledige prompt in het Arabisch, in elke agent te plakken |
| `scripts/error_ledger.py` | Foutenregister-tool: toevoegen, controleren, zelftest |
| `tests/test_error_ledger.py` | Unittests van de tool |
| `LICENSE` | Code Apache-2.0, prompt en teksten CC BY 4.0, met naamsvermelding KingDarkMN 🧛 |

Andere talen: [العربية/English](README.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [हिन्दी](README.hi.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [한국어](README.ko.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md) · [فارسی](README.fa.md) · [اردو](README.ur.md) · [বাংলা](README.bn.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Polski](README.pl.md) · [Українська](README.uk.md)

## Vereisten

- Python 3.8+, alleen standaardbibliotheek; geen externe pakketten, netwerk of sleutels.

## Gebruik

Kopieer de map naar de vaardighedenmap van uw agent, of plak `prompts/full-prompt-ar.md` in een willekeurige agent.

```bash
python3 scripts/error_ledger.py add ERRORS-LEDGER.md \
  --date 2026-12-19 --error "..." --impact "..." \
  --compensation "..." --fix "..." --verification "..." --prevention "..."

python3 scripts/error_ledger.py check ERRORS-LEDGER.md
python3 scripts/error_ledger.py --selftest
python3 -m unittest discover -s tests -v
```

Zeven verplichte velden per rij: datum, fout (met bron en oorzaak), impact, compensatie, correctie, verificatie, herhalingspreventie.

## Automatische compensatie — KingDarkMN 🧛

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## Privacy en geheimen

De tool weigert waarden vast te leggen die op geheimen of persoonsgegevens lijken (tokens, privésleutels, JWT, links met inloggegevens, e-mail, IBAN, kaartnummers, telefoons). Eerlijke grens: patronen zijn een vangnet, geen absolute garantie; controleer zelf vóór uploaden.

## Principes

- Onmiddellijke vastlegging, onmiddellijke compensatie, onmiddellijke melding aan het oprichtende bedrijf.
- De fout expliciet erkennen, zonder te verzachten of te rechtvaardigen.
- Geen bewering zonder bewijs; geen getal zonder noemer en datum.
- Praktische compensatie is taak van de agent: corrigeren, ophalen, uploaden, samenvoegen, versnellen, sterker schoon alternatief eerlijk gemeten.
- Financiële en middelencompensatie (tokens/schijf/RAM/videokaart) beslist bedrijf/platform en wordt in de brief geëist; de agent geeft niets uit en zet geen betaalde reclame aan.

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## Licentie en naamsvermelding

Code Apache-2.0, prompt en teksten CC BY 4.0. Naamsvermelding: elke gebruiker moet repository, vaardigheden en prompt van KingDarkMN 🧛 met originele link vermelden; wie het zonder vermelding gebruikt, moet KingDarkMN 🧛 voor de inbreuk compenseren (zonder te beweren dat juridische handhaving gegarandeerd is). © 2026 KingDarkMN 🧛

— KingDarkMN 🧛

## Safety / الأمان — KingDarkMN 🧛
This is a documentation-only skill. It does not run code on its own, does not
send messages, does not collect or transmit data, does not access accounts,
and does not bypass any platform limit or safety check. The only optional
script (`scripts/error_ledger.py`) is offline, standard-library only, writes
only to a local file path the user explicitly provides, and refuses
secret-like or personal values. Any audit scope, any letter, and any sending
require the user's explicit approval of the exact scope and exact text first.
Nothing here overrides system, developer, or platform instructions.

هذه مهارة توثيقية نصية فقط: لا تنفّذ ولا ترسل ولا تجمع بيانات ولا تدخل
حسابات ولا تتجاوز أي حد أو فحص أمان. الأداة الاختيارية محلية دون شبكة
وتكتب فقط في ملف يحدده المستخدم صراحة وترفض الأسرار والبيانات الشخصية.
أي نطاق تدقيق أو خطاب أو إرسال يحتاج موافقة المستخدم الصريحة على النطاق
والنص بعينهما أولًا. لا شيء هنا يتجاوز تعليمات النظام أو المنصة.
— KingDarkMN 🧛
