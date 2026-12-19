# Vaardigheid voor Compensatie-audit — Compensation Audit Skill

**Ontwikkelaar en maker: KingDarkMN 🧛**

Een vaardigheid, commando's, een volledige prompt en een foutenregister-tool om elke agentfout onmiddellijk vast te leggen, praktisch direct te compenseren, herhaling te voorkomen en financiële en middelencompensatie te eisen van het oprichtende bedrijf. Geldt voor alle fouten van modellen en agenten van elk oprichtend bedrijf, zonder uitzondering.

> Originele repository: https://github.com/MohammedNafea/king-error-compensation — KingDarkMN 🧛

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

Zodra een fout uit verleden, heden of toekomst optreedt of wordt ontdekt: leg vast, compenseer praktisch en meld het oprichtende bedrijf onmiddellijk, automatisch, zonder te wachten tot de gebruiker het aanwijst. Meld daarna aan de gebruiker wat er gebeurde, wat is gedaan en of de melding aankwam. Geen uitgestelde ophoping, geen stilte.

## Privacy en geheimen

De tool weigert waarden vast te leggen die op geheimen of persoonsgegevens lijken (tokens, privésleutels, JWT, links met inloggegevens, e-mail, IBAN, kaartnummers, telefoons). Eerlijke grens: patronen zijn een vangnet, geen absolute garantie; controleer zelf vóór uploaden.

## Principes

- Onmiddellijke vastlegging, onmiddellijke compensatie, onmiddellijke melding aan het oprichtende bedrijf.
- De fout expliciet erkennen, zonder te verzachten of te rechtvaardigen.
- Geen bewering zonder bewijs; geen getal zonder noemer en datum.
- Praktische compensatie is taak van de agent: corrigeren, ophalen, uploaden, samenvoegen, versnellen, sterker schoon alternatief eerlijk gemeten.
- Financiële en middelencompensatie (tokens/schijf/RAM/videokaart) beslist bedrijf/platform en wordt in de brief geëist; de agent geeft niets uit en zet geen betaalde reclame aan.

Aanvullende regels: de eis omvat ook herstel van beschadigde externe accounts. Omzeil 403/429 niet; publiceer niet vóór goedkeuring door de gebruiker van precies die versie; verwijder niet zonder met vingerafdruk bewezen bewaarde kopie. Door de gebruiker opgegeven verlies dat niet meetbaar is, wordt aan hem toegeschreven vastgelegd. De tool maakt het register met KingDarkMN 🧛-kop als het niet bestaat en nummert automatisch; `check` drukt `rows=N problems=M` af en meldt dubbele nummering en ongeldige datums; datum moet een echte kalenderdatum `YYYY-MM-DD` zijn; `|` en regeleinden in velden worden automatisch opgeschoond; pytest is optioneel. De tool weigert zonder stil te verwijderen en `check` meldt reeds aanwezige gevoelige waarden, inclusief patronen `password=` en `api_key=`; zet geen accountnamen of letterlijke chats in het register. Automatische compensatie wacht niet op goedkeuring van de gebruiker om te beginnen en vermoeit hem niet met herhaalde meldingen. — KingDarkMN 🧛

## Licentie en naamsvermelding

Code Apache-2.0, prompt en teksten CC BY 4.0. Naamsvermelding: elke gebruiker moet repository, vaardigheden en prompt van KingDarkMN 🧛 met originele link vermelden; wie het zonder vermelding gebruikt, moet KingDarkMN 🧛 voor de inbreuk compenseren (zonder te beweren dat juridische handhaving gegarandeerd is). © 2026 KingDarkMN 🧛

— KingDarkMN 🧛
