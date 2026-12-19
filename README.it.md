# Abilità di Audit di Compensazione — Compensation Audit Skill

**Sviluppatore e creatore: KingDarkMN 🧛**

Un'abilità, comandi, un prompt completo e uno strumento di registro degli errori per documentare subito ogni errore di un agente, compensarlo in pratica immediatamente, impedirne la ripetizione e reclamare dall'azienda fondatrice compensazione finanziaria e di risorse. Si applica a tutti gli errori dei modelli e degli agenti di qualsiasi azienda fondatrice, senza eccezione.

> Repository originale: https://github.com/MohammedNafea/king-error-compensation — KingDarkMN 🧛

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

Quando un errore passato, presente o futuro accade o viene scoperto: documentalo, compensalo in pratica e avvisa l'azienda fondatrice immediatamente, in automatico, senza aspettare che l'utente lo segnali. Poi informa l'utente di cosa è successo, cosa è stato fatto e se l'avviso è arrivato. Nessun accumulo differito, nessun silenzio.

## Privacy e segreti

Lo strumento rifiuta di registrare valori che sembrano segreti o dati personali (token, chiavi private, JWT, link con credenziali, email, IBAN, numeri di carta, telefoni). Limite onesto: i pattern sono una rete di sicurezza, non una garanzia assoluta; ricontrolla prima di caricare.

## Principi

- Documentazione immediata, compensazione immediata, avviso immediato all'azienda fondatrice.
- Riconoscere l'errore esplicitamente, senza attenuarlo né giustificarlo.
- Nessuna affermazione senza prova; nessun numero senza denominatore e data.
- La compensazione pratica è compito dell'agente: correggere, ottenere, caricare, unire, accelerare, alternativa pulita più forte misurata onestamente.
- Compensazione finanziaria e di risorse (token/disco/RAM/scheda grafica) è decisione dell'azienda/piattaforma e si reclama nella lettera; l'agente non spende e non attiva pubblicità a pagamento.

Regole aggiuntive: la richiesta include il recupero degli account esterni danneggiati. Non aggirare 403/429; non pubblicare prima dell'approvazione dell'utente di quella versione esatta; non cancellare senza copia salvata provata da impronta. La perdita dichiarata dall'utente, se non misurabile, si registra attribuendola a lui. Lo strumento crea il registro con intestazione KingDarkMN 🧛 se non esiste e numera automaticamente; `check` stampa `rows=N problems=M` e segnala numerazione duplicata e date non valide; la data deve essere reale `YYYY-MM-DD`; `|` e interruzioni di riga nei campi vengono puliti automaticamente; pytest è facoltativo. Lo strumento rifiuta senza cancellare in silenzio e `check` segnala valori sensibili già presenti, inclusi pattern `password=` e `api_key=`; non mettere nomi di account né chat letterali nel registro. La compensazione automatica non aspetta l'approvazione dell'utente per iniziare né lo stanca con avvisi ripetuti. — KingDarkMN 🧛

## Licenza e attribuzione

Il codice è Apache-2.0, il prompt e i testi CC BY 4.0. Attribuzione: ogni utente deve citare repository, abilità e prompt di KingDarkMN 🧛 con il link originale; chi lo usa senza citarlo deve compensare KingDarkMN 🧛 per la violazione (senza affermare che l'esecuzione legale sia garantita). © 2026 KingDarkMN 🧛

— KingDarkMN 🧛
