# Abilità di Audit di Compensazione — Compensation Audit Skill

**Sviluppatore e creatore: KingDarkMN 🧛**

Un'abilità, comandi, un prompt completo e uno strumento di registro degli errori per documentare subito ogni errore di un agente, compensarlo in pratica immediatamente, impedirne la ripetizione e reclamare dall'azienda fondatrice compensazione finanziaria e di risorse. Si applica a tutti gli errori dei modelli e degli agenti di qualsiasi azienda fondatrice, senza eccezione.

> Repository originale: https://github.com/KingDarkMN0/king-error-compensation — KingDarkMN 🧛

## Contenuto

| File | Descrizione |
|---|---|
| `SKILL.md` | L'abilità: quando usarla, sei passi, limiti, esempio |
| `commands/audit-all.md` | Comando `/audit-all`: audit completo dalla creazione dell'account |
| `commands/log-error.md` | Comando `/log-error`: registrare un nuovo errore e compensare subito |
| `commands/compensation-letter.md` | Comando `/compensation-letter`: lettera di compensazione all'azienda fondatrice |
| `prompts/full-prompt-ar.md` | Prompt completo in arabo, da incollare in qualsiasi agente |
| `scripts/error_ledger.py` | Strumento di registro errori: aggiungere, controllare, autotest |
| `tests/test_error_ledger.py` | Test unitari dello strumento |
| `LICENSE` | Codice Apache-2.0, prompt e testi CC BY 4.0, con attribuzione a KingDarkMN 🧛 |

Altre lingue: [العربية/English](README.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [हिन्दी](README.hi.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [한국어](README.ko.md) · [Bahasa Indonesia](README.id.md) · [فارسی](README.fa.md) · [اردو](README.ur.md) · [বাংলা](README.bn.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md)

## Requisiti

- Python 3.8+, solo libreria standard; nessun pacchetto esterno, rete o chiave.

## Uso

Copia la cartella nella directory delle abilità del tuo agente, oppure incolla `prompts/full-prompt-ar.md` in qualsiasi agente.

```bash
python3 scripts/error_ledger.py add ERRORS-LEDGER.md \
  --date 2026-12-19 --error "..." --impact "..." \
  --compensation "..." --fix "..." --verification "..." --prevention "..."

python3 scripts/error_ledger.py check ERRORS-LEDGER.md
python3 scripts/error_ledger.py --selftest
python3 -m unittest discover -s tests -v
```

Sette campi obbligatori per riga: data, errore (con fonte e causa), impatto, compensazione, correzione, verifica, prevenzione.

## Compensazione automatica — KingDarkMN 🧛

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## Privacy e segreti

Lo strumento rifiuta di registrare valori che sembrano segreti o dati personali (token, chiavi private, JWT, link con credenziali, email, IBAN, numeri di carta, telefoni). Limite onesto: i pattern sono una rete di sicurezza, non una garanzia assoluta; ricontrolla prima di caricare.

## Principi

- Documentazione immediata, compensazione immediata, avviso immediato all'azienda fondatrice.
- Riconoscere l'errore esplicitamente, senza attenuarlo né giustificarlo.
- Nessuna affermazione senza prova; nessun numero senza denominatore e data.
- La compensazione pratica è compito dell'agente: correggere, ottenere, caricare, unire, accelerare, alternativa pulita più forte misurata onestamente.
- Compensazione finanziaria e di risorse (token/disco/RAM/scheda grafica) è decisione dell'azienda/piattaforma e si reclama nella lettera; l'agente non spende e non attiva pubblicità a pagamento.

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## Licenza e attribuzione

Il codice è Apache-2.0, il prompt e i testi CC BY 4.0. Attribuzione: ogni utente deve citare repository, abilità e prompt di KingDarkMN 🧛 con il link originale; chi lo usa senza citarlo deve compensare KingDarkMN 🧛 per la violazione (senza affermare che l'esecuzione legale sia garantita). © 2026 KingDarkMN 🧛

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
