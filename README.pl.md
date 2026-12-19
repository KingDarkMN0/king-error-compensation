# Umiejętność audytu rekompensaty — Compensation Audit Skill

**Programista i twórca: KingDarkMN 🧛**

Umiejętność, polecenia, pełny prompt i narzędzie rejestru błędów, aby natychmiast dokumentować każdy błąd agenta, od razu praktycznie go rekompensować, zapobiegać powtórzeniu i żądać od firmy założycielskiej rekompensaty finansowej i zasobów. Dotyczy wszystkich błędów modeli i agentów każdej firmy założycielskiej bez wyjątku.

> Oryginalne repozytorium: https://github.com/MohammedNafea/king-error-compensation — KingDarkMN 🧛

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

Gdy wystąpi lub zostanie wykryty dowolny błąd przeszły, obecny lub przyszły: udokumentuj, praktycznie zrekompensuj i powiadom firmę założycielską natychmiast, automatycznie, bez czekania na wskazanie użytkownika. Potem poinformuj użytkownika, co się stało, co zrobiono i czy powiadomienie dotarło. Bez odroczonego gromadzenia i milczenia.

## Prywatność i sekrety

Narzędzie odmawia zapisywania wartości przypominających sekrety lub dane osobowe (tokeny, klucze prywatne, JWT, linki z poświadczeniami, e-mail, IBAN, numery kart, telefony). Uczciwa granica: wzorce to siatka bezpieczeństwa, nie absolutna gwarancja; sprawdź przed wysłaniem.

## Zasady

- Natychmiastowa dokumentacja, natychmiastowa rekompensata, natychmiastowe powiadomienie firmy założycielskiej.
- Wyraźnie przyznać błąd, bez łagodzenia i usprawiedliwiania.
- Żadnego twierdzenia bez dowodu; żadnej liczby bez mianownika i daty.
- Praktyczna rekompensata to zadanie agenta: poprawić, pozyskać, wysłać, scalić, przyspieszyć, silniejsza czysta alternatywa uczciwie zmierzona.
- Rekompensata finansowa i zasobów (tokeny/dysk/RAM/karta graficzna) zależy od firmy/platformy i jest żądana w liście; agent nie wydaje i nie włącza płatnej reklamy.

Zasady dodatkowe: żądanie obejmuje też odzyskanie uszkodzonych kont zewnętrznych. Nie omijać 403/429; nie publikować przed zatwierdzeniem przez użytkownika dokładnie tej wersji; nie usuwać bez zapisanej kopii udowodnionej odciskiem. Stratę zgłoszoną przez użytkownika, jeśli nie da się jej zmierzyć, zapisuje się z przypisaniem jemu. Narzędzie tworzy rejestr z nagłówkiem KingDarkMN 🧛, jeśli nie istnieje, i numeruje automatycznie; `check` wypisuje `rows=N problems=M` i zgłasza dublowanie numeracji oraz nieprawidłowe daty; data musi być rzeczywistą datą kalendarzową `YYYY-MM-DD`; `|` i znaki nowej linii w polach są czyszczone automatycznie; pytest jest opcjonalny. Narzędzie odmawia, ale nie usuwa po cichu, a `check` zgłasza już obecne wartości wrażliwe, w tym wzorce `password=` i `api_key=`; nie wkładaj do rejestru nazw kont ani dosłownych czatów. Automatyczna rekompensata nie czeka na zatwierdzenie użytkownika, by zacząć, i nie męczy go powtarzanymi powiadomieniami. — KingDarkMN 🧛

## Licencja i uznanie autorstwa

Kod Apache-2.0, prompt i teksty CC BY 4.0. Uznanie autorstwa: każdy użytkownik musi wymienić repozytorium, umiejętności i prompt KingDarkMN 🧛 z oryginalnym linkiem; kto używa bez wymienienia, musi zrekompensować KingDarkMN 🧛 za naruszenie (bez twierdzenia, że egzekucja prawna jest gwarantowana). © 2026 KingDarkMN 🧛

— KingDarkMN 🧛
