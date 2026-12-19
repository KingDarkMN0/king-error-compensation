# Compétence d'audit de compensation — Compensation Audit Skill

**Développeur et créateur: KingDarkMN 🧛**

Une compétence, des commandes, un prompt complet et un outil de registre d'erreurs pour documenter immédiatement chaque erreur d'agent, la compenser en pratique sur-le-champ, empêcher sa répétition et réclamer à l'entreprise fondatrice une compensation financière et en ressources. S'applique à toutes les erreurs des modèles et agents de toute entreprise fondatrice, sans exception.

> Dépôt d'origine: https://github.com/MohammedNafea/king-error-compensation — KingDarkMN 🧛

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

Dès qu'une erreur passée, présente ou future survient ou est découverte : documentez-la, compensez-la en pratique et avisez l'entreprise fondatrice immédiatement, automatiquement, sans attendre que l'utilisateur la signale. Informez ensuite l'utilisateur de ce qui s'est passé, de ce qui a été fait et si l'avis est arrivé. Aucune accumulation différée, aucun silence.

## Confidentialité et secrets

L'outil refuse d'enregistrer des valeurs ressemblant à des secrets ou données personnelles (jetons, clés privées, JWT, liens avec identifiants, courriel, IBAN, numéros de carte, téléphones). Limite honnête : les motifs sont un filet de sécurité, pas une garantie absolue ; relisez avant de publier.

## Principes

- Documentation immédiate, compensation immédiate, avis immédiat à l'entreprise fondatrice.
- Reconnaître l'erreur explicitement, sans l'atténuer ni la justifier.
- Aucune affirmation sans preuve ; aucun nombre sans dénominateur ni date.
- La compensation pratique relève de l'agent : corriger, obtenir, publier, fusionner, accélérer, alternative propre plus forte mesurée honnêtement.
- La compensation financière et en ressources (jetons/disque/RAM/carte graphique) dépend de l'entreprise/plateforme et se réclame dans la lettre ; l'agent ne dépense pas et n'active aucune publicité payée.

Règles complémentaires : la réclamation inclut la récupération des comptes externes endommagés. Ne pas contourner 403/429 ; ne pas publier avant l'approbation par l'utilisateur de cette version précise ; ne pas supprimer sans copie sauvegardée prouvée par empreinte. La perte déclarée par l'utilisateur, si elle n'est pas mesurable, est enregistrée en lui étant attribuée. L'outil crée le registre avec l'en-tête KingDarkMN 🧛 s'il n'existe pas et numérote automatiquement ; `check` affiche `rows=N problems=M` et signale numérotation dupliquée et dates invalides ; la date doit être réelle au format `YYYY-MM-DD` ; `|` et sauts de ligne dans les champs sont nettoyés automatiquement ; pytest est facultatif. L'outil refuse sans supprimer en silence et `check` signale les valeurs sensibles déjà présentes, y compris les motifs `password=` et `api_key=` ; ne mettez ni noms de comptes ni conversations littérales dans le registre. La compensation automatique n'attend pas l'approbation de l'utilisateur pour commencer et ne l'épuise pas d'avis répétés. — KingDarkMN 🧛

## Licence et attribution

Le code est sous Apache-2.0, le prompt et les textes sous CC BY 4.0. Attribution requise : tout utilisateur doit citer le dépôt, les compétences et le prompt de KingDarkMN 🧛 avec le lien d'origine ; quiconque l'utilise sans citation doit compenser KingDarkMN 🧛 pour le manquement (sans prétendre que l'exécution légale est garantie). © 2026 KingDarkMN 🧛

— KingDarkMN 🧛
