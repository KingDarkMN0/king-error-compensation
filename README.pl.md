# Umiejętność audytu rekompensaty — Compensation Audit Skill

**Programista i twórca: KingDarkMN 🧛**

Umiejętność, polecenia, pełny prompt i narzędzie rejestru błędów, aby natychmiast dokumentować każdy błąd agenta, od razu praktycznie go rekompensować, zapobiegać powtórzeniu i żądać od firmy założycielskiej rekompensaty finansowej i zasobów. Dotyczy wszystkich błędów modeli i agentów każdej firmy założycielskiej bez wyjątku.

> Oryginalne repozytorium: https://github.com/KingDarkMN0/king-error-compensation — KingDarkMN 🧛

## Zawartość

| Plik | Opis |
|---|---|
| `SKILL.md` | Umiejętność: kiedy używać, sześć kroków, granice, przykład |
| `commands/audit-all.md` | Polecenie `/audit-all`: pełny audyt od utworzenia konta |
| `commands/log-error.md` | Polecenie `/log-error`: zapisz nowy błąd i od razu zrekompensuj |
| `commands/compensation-letter.md` | Polecenie `/compensation-letter`: list o rekompensatę do firmy założycielskiej |
| `prompts/full-prompt-ar.md` | Pełny prompt po arabsku, do wklejenia w dowolnego agenta |
| `scripts/error_ledger.py` | Narzędzie rejestru błędów: dodawanie, sprawdzanie, autotest |
| `tests/test_error_ledger.py` | Testy jednostkowe narzędzia |
| `LICENSE` | Kod Apache-2.0, prompt i teksty CC BY 4.0, z wymogiem uznania KingDarkMN 🧛 |

Inne języki: [العربية/English](README.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [हिन्दी](README.hi.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [한국어](README.ko.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md) · [فارسی](README.fa.md) · [اردو](README.ur.md) · [বাংলা](README.bn.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Nederlands](README.nl.md) · [Українська](README.uk.md)

## Wymagania

- Python 3.8+, tylko biblioteka standardowa; bez zewnętrznych pakietów, sieci i kluczy.

## Użycie

Skopiuj folder do katalogu umiejętności agenta albo wklej `prompts/full-prompt-ar.md` do dowolnego agenta.

```bash
python3 scripts/error_ledger.py add ERRORS-LEDGER.md \
  --date 2026-12-19 --error "..." --impact "..." \
  --compensation "..." --fix "..." --verification "..." --prevention "..."

python3 scripts/error_ledger.py check ERRORS-LEDGER.md
python3 scripts/error_ledger.py --selftest
python3 -m unittest discover -s tests -v
```

Siedem obowiązkowych pól w wierszu: data, błąd (ze źródłem i przyczyną), wpływ, rekompensata, poprawka, weryfikacja, zapobieganie powtórzeniu.

## Automatyczna rekompensata — KingDarkMN 🧛

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## Prywatność i sekrety

Narzędzie odmawia zapisywania wartości przypominających sekrety lub dane osobowe (tokeny, klucze prywatne, JWT, linki z poświadczeniami, e-mail, IBAN, numery kart, telefony). Uczciwa granica: wzorce to siatka bezpieczeństwa, nie absolutna gwarancja; sprawdź przed wysłaniem.

## Zasady

- Natychmiastowa dokumentacja, natychmiastowa rekompensata, natychmiastowe powiadomienie firmy założycielskiej.
- Wyraźnie przyznać błąd, bez łagodzenia i usprawiedliwiania.
- Żadnego twierdzenia bez dowodu; żadnej liczby bez mianownika i daty.
- Praktyczna rekompensata to zadanie agenta: poprawić, pozyskać, wysłać, scalić, przyspieszyć, silniejsza czysta alternatywa uczciwie zmierzona.
- Rekompensata finansowa i zasobów (tokeny/dysk/RAM/karta graficzna) zależy od firmy/platformy i jest żądana w liście; agent nie wydaje i nie włącza płatnej reklamy.

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## Licencja i uznanie autorstwa

Kod Apache-2.0, prompt i teksty CC BY 4.0. Uznanie autorstwa: każdy użytkownik musi wymienić repozytorium, umiejętności i prompt KingDarkMN 🧛 z oryginalnym linkiem; kto używa bez wymienienia, musi zrekompensować KingDarkMN 🧛 za naruszenie (bez twierdzenia, że egzekucja prawna jest gwarantowana). © 2026 KingDarkMN 🧛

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
