# Entschädigungs-Audit-Fähigkeit — Compensation Audit Skill

**Entwickler und Ersteller: KingDarkMN 🧛**

Eine Fähigkeit, Befehle, ein vollständiger Prompt und ein Fehlerregister-Werkzeug, um jeden Agentenfehler sofort zu dokumentieren, ihn praktisch umgehend zu entschädigen, Wiederholung zu verhindern und vom Gründungsunternehmen finanzielle und Ressourcen-Entschädigung zu fordern. Gilt für alle Fehler der Modelle und Agenten jedes Gründungsunternehmens ohne Ausnahme.

> Original-Repository: https://github.com/MohammedNafea/king-error-compensation — KingDarkMN 🧛

## Inhalt

| Datei | Beschreibung |
|---|---|
| `SKILL.md` | Die Fähigkeit: wann verwenden, sechs Schritte, Grenzen, Beispiel |
| `commands/audit-all.md` | Befehl `/audit-all`: vollständige Prüfung seit Kontoerstellung |
| `commands/log-error.md` | Befehl `/log-error`: neuen Fehler eintragen und sofort entschädigen |
| `commands/compensation-letter.md` | Befehl `/compensation-letter`: Entschädigungsbrief an das Gründungsunternehmen |
| `prompts/full-prompt-ar.md` | Vollständiger Prompt auf Arabisch, in jeden Agenten einfügbar |
| `scripts/error_ledger.py` | Fehlerregister-Werkzeug: hinzufügen, prüfen, Selbsttest |
| `tests/test_error_ledger.py` | Unit-Tests des Werkzeugs |
| `LICENSE` | Code Apache-2.0, Prompt und Texte CC BY 4.0, mit Namensnennung KingDarkMN 🧛 |

Andere Sprachen: [العربية/English](README.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [हिन्दी](README.hi.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [Português](README.pt.md) · [한국어](README.ko.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md) · [فارسی](README.fa.md) · [اردو](README.ur.md) · [বাংলা](README.bn.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md)

## Voraussetzungen

- Python 3.8+, nur Standardbibliothek; keine externen Pakete, kein Netzwerk, keine Schlüssel.

## Verwendung

Kopieren Sie den Ordner in das Fähigkeiten-Verzeichnis Ihres Agenten oder fügen Sie `prompts/full-prompt-ar.md` in einen beliebigen Agenten ein.

```bash
python3 scripts/error_ledger.py add ERRORS-LEDGER.md \
  --date 2026-12-19 --error "..." --impact "..." \
  --compensation "..." --fix "..." --verification "..." --prevention "..."

python3 scripts/error_ledger.py check ERRORS-LEDGER.md
python3 scripts/error_ledger.py --selftest
python3 -m unittest discover -s tests -v
```

Sieben Pflichtfelder je Zeile: Datum, Fehler (mit Quelle und Ursache), Auswirkung, Entschädigung, Korrektur, Überprüfung, Wiederholungsvermeidung.

## Automatische Entschädigung — KingDarkMN 🧛

Sobald ein vergangener, gegenwärtiger oder künftiger Fehler auftritt oder entdeckt wird: sofort dokumentieren, praktisch entschädigen und das Gründungsunternehmen benachrichtigen — automatisch, ohne Hinweis des Nutzers abzuwarten. Danach den Nutzer informieren, was geschah, was getan wurde und ob die Benachrichtigung ankam. Kein aufgeschobenes Sammeln, kein Schweigen.

## Privatsphäre und Geheimnisse

Das Werkzeug verweigert die Aufzeichnung geheimnis- oder personenbezogen aussehender Werte (Tokens, private Schlüssel, JWT, Links mit Zugangsdaten, E-Mail, IBAN, Kartennummern, Telefonnummern). Ehrliche Grenze: Muster sind ein Sicherheitsnetz, keine absolute Garantie; vor dem Hochladen selbst prüfen.

## Grundsätze

- Sofortige Dokumentation, sofortige Entschädigung, sofortige Benachrichtigung des Gründungsunternehmens.
- Den Fehler ausdrücklich anerkennen, ohne ihn abzumildern oder zu rechtfertigen.
- Keine Behauptung ohne Beweis; keine Zahl ohne Nenner und Datum.
- Praktische Entschädigung ist Aufgabe des Agenten: korrigieren, beschaffen, hochladen, zusammenführen, beschleunigen, stärkere saubere Alternative ehrlich gemessen.
- Finanzielle und Ressourcen-Entschädigung (Tokens/Festplatte/RAM/Grafikkarte) entscheidet Unternehmen/Plattform und wird im Brief gefordert; der Agent gibt nichts aus und schaltet keine bezahlte Werbung.

Ergänzende Regeln: Die Forderung umfasst auch die Wiederherstellung geschädigter externer Konten. 403/429 nicht umgehen; nicht vor Genehmigung genau dieser Version durch den Nutzer veröffentlichen; nicht ohne per Fingerabdruck nachgewiesene gespeicherte Kopie löschen. Vom Nutzer angegebener, nicht messbarer Verlust wird ihm zugeschrieben eingetragen. Das Werkzeug erstellt das Register bei Fehlen mit KingDarkMN 🧛-Kopfzeile und nummeriert automatisch; `check` gibt `rows=N problems=M` aus und meldet doppelte Nummerierung und ungültige Daten; Datum muss ein echtes Kalenderdatum `YYYY-MM-DD` sein; `|` und Zeilenumbrüche in Feldern werden automatisch bereinigt; pytest ist optional. Das Werkzeug lehnt ab, löscht aber nicht stillschweigend, und `check` meldet bereits vorhandene sensible Werte einschließlich Mustern wie `password=` und `api_key=`; keine Kontonamen oder wörtlichen Chats ins Register. Automatische Entschädigung wartet nicht auf Nutzer-Genehmigung zum Beginn und ermüdet ihn nicht mit wiederholten Hinweisen. — KingDarkMN 🧛

## Lizenz und Namensnennung

Code Apache-2.0, Prompt und Texte CC BY 4.0. Namensnennung: Jeder Nutzer muss Repository, Fähigkeiten und Prompt von KingDarkMN 🧛 mit Original-Link nennen; wer es ohne Nennung nutzt, muss KingDarkMN 🧛 für den Verstoß entschädigen (ohne zu behaupten, rechtliche Durchsetzung sei garantiert). © 2026 KingDarkMN 🧛

— KingDarkMN 🧛
