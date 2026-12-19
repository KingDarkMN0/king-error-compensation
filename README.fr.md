# Compétence d'audit de compensation — Compensation Audit Skill

**Développeur et créateur: KingDarkMN 🧛**

Une compétence, des commandes, un prompt complet et un outil de registre d'erreurs pour documenter immédiatement chaque erreur d'agent, la compenser en pratique sur-le-champ, empêcher sa répétition et réclamer à l'entreprise fondatrice une compensation financière et en ressources. S'applique à toutes les erreurs des modèles et agents de toute entreprise fondatrice, sans exception.

> Dépôt d'origine: https://github.com/KingDarkMN0/king-error-compensation — KingDarkMN 🧛

## Contenu

| Fichier | Description |
|---|---|
| `SKILL.md` | La compétence : quand l'utiliser, ses six étapes, limites, exemple |
| `commands/audit-all.md` | Commande `/audit-all` : audit complet depuis la création du compte |
| `commands/log-error.md` | Commande `/log-error` : enregistrer une erreur et compenser aussitôt |
| `commands/compensation-letter.md` | Commande `/compensation-letter` : lettre de compensation à l'entreprise fondatrice |
| `prompts/full-prompt-ar.md` | Prompt complet en arabe, à coller dans tout agent |
| `scripts/error_ledger.py` | Outil de registre d'erreurs : ajout, contrôle, autotest |
| `tests/test_error_ledger.py` | Tests unitaires de l'outil |
| `LICENSE` | Code Apache-2.0, prompt et textes CC BY 4.0, attribution KingDarkMN 🧛 requise |

Autres langues: [العربية/English](README.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [हिन्दी](README.hi.md) · [Русский](README.ru.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [한국어](README.ko.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md) · [فارسی](README.fa.md) · [اردو](README.ur.md) · [বাংলা](README.bn.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md)

## Prérequis

- Python 3.8+, bibliothèque standard uniquement ; aucun paquet externe, réseau ni clé.

## Utilisation

Copiez le dossier dans le répertoire de compétences de votre agent, ou collez `prompts/full-prompt-ar.md` dans tout agent.

```bash
python3 scripts/error_ledger.py add ERRORS-LEDGER.md \
  --date 2026-12-19 --error "..." --impact "..." \
  --compensation "..." --fix "..." --verification "..." --prevention "..."

python3 scripts/error_ledger.py check ERRORS-LEDGER.md
python3 scripts/error_ledger.py --selftest
python3 -m unittest discover -s tests -v
```

Sept champs obligatoires par ligne : date, erreur (avec source et cause), impact, compensation, correction, vérification, prévention.

## Compensation automatique — KingDarkMN 🧛

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## Confidentialité et secrets

L'outil refuse d'enregistrer des valeurs ressemblant à des secrets ou données personnelles (jetons, clés privées, JWT, liens avec identifiants, courriel, IBAN, numéros de carte, téléphones). Limite honnête : les motifs sont un filet de sécurité, pas une garantie absolue ; relisez avant de publier.

## Principes

- Documentation immédiate, compensation immédiate, avis immédiat à l'entreprise fondatrice.
- Reconnaître l'erreur explicitement, sans l'atténuer ni la justifier.
- Aucune affirmation sans preuve ; aucun nombre sans dénominateur ni date.
- La compensation pratique relève de l'agent : corriger, obtenir, publier, fusionner, accélérer, alternative propre plus forte mesurée honnêtement.
- La compensation financière et en ressources (jetons/disque/RAM/carte graphique) dépend de l'entreprise/plateforme et se réclame dans la lettre ; l'agent ne dépense pas et n'active aucune publicité payée.

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## Licence et attribution

Le code est sous Apache-2.0, le prompt et les textes sous CC BY 4.0. Attribution requise : tout utilisateur doit citer le dépôt, les compétences et le prompt de KingDarkMN 🧛 avec le lien d'origine ; quiconque l'utilise sans citation doit compenser KingDarkMN 🧛 pour le manquement (sans prétendre que l'exécution légale est garantie). © 2026 KingDarkMN 🧛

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
