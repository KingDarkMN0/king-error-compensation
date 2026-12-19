# Habilidad de Auditoría de Compensación — Compensation Audit Skill

**Desarrollador y creador: KingDarkMN 🧛**

Una habilidad, comandos, un prompt completo y una herramienta de registro de errores para documentar cada error de un agente de inmediato, compensarlo en la práctica al instante, evitar que se repita y reclamar a la empresa fundadora compensación económica y de recursos. Se aplica a todos los errores de los modelos y agentes de cualquier empresa fundadora, sin excepción, y no se limita a una sola empresa.

> Repositorio original: https://github.com/KingDarkMN0/king-error-compensation — KingDarkMN 🧛

## Contenido

| Archivo | Descripción |
|---|---|
| `SKILL.md` | La habilidad: cuándo usarla, sus seis pasos, límites y un ejemplo |
| `commands/audit-all.md` | Comando `/audit-all`: auditoría completa desde la creación de la cuenta |
| `commands/log-error.md` | Comando `/log-error`: registrar un error nuevo y compensarlo al instante |
| `commands/compensation-letter.md` | Comando `/compensation-letter`: carta de compensación a la empresa fundadora |
| `prompts/full-prompt-ar.md` | Prompt completo en árabe, para pegar en cualquier agente |
| `scripts/error_ledger.py` | Herramienta de registro de errores: añadir, comprobar, autoprueba |
| `tests/test_error_ledger.py` | Pruebas unitarias de la herramienta |
| `LICENSE` | Código Apache-2.0 y prompt/textos CC BY 4.0, con requisito de atribución a KingDarkMN 🧛 |

Otros idiomas: [العربية/English](README.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Türkçe](README.tr.md) · [हिन्दी](README.hi.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [한국어](README.ko.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md) · [فارسی](README.fa.md) · [اردو](README.ur.md) · [বাংলা](README.bn.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md)

## Requisitos

- Python 3.8+, solo biblioteca estándar; sin paquetes externos, sin red, sin claves.

## Uso

Copia la carpeta al directorio de habilidades de tu agente, o pega `prompts/full-prompt-ar.md` en cualquier agente.

```bash
python3 scripts/error_ledger.py add ERRORS-LEDGER.md \
  --date 2026-12-19 --error "Fuente/causa: ..." --impact "Impacto con números y denominadores" \
  --compensation "..." --fix "..." --verification "..." --prevention "..."

python3 scripts/error_ledger.py check ERRORS-LEDGER.md
python3 scripts/error_ledger.py --selftest
python3 -m unittest discover -s tests -v
```

Siete campos obligatorios por fila: fecha, error (con fuente y causa), impacto, compensación, corrección, verificación y prevención de repetición.

## Compensación automática — KingDarkMN 🧛

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## Privacidad y secretos

La herramienta rechaza registrar valores que parezcan secretos o datos personales (tokens, claves privadas, JWT, enlaces con credenciales, correo, IBAN, números de tarjeta, teléfonos), y `check` también informa de esos valores si ya están en el registro. Límite honesto: los patrones (regex) son una red de seguridad, no una garantía absoluta; revisa el texto antes de subirlo.

## Principios

- Documentación inmediata, compensación inmediata y aviso inmediato a la empresa fundadora.
- Reconocer el error explícitamente, sin suavizarlo ni justificarlo.
- Ninguna afirmación sin prueba; ningún número sin denominador y fecha.
- La compensación práctica es tarea del agente: corregir, obtener, subir, fusionar, acelerar y ofrecer una alternativa limpia más fuerte, medida con honestidad.
- La compensación económica y de recursos (tokens/disco/RAM/tarjeta gráfica) y la recuperación de cuentas externas dependen de la empresa/plataforma y se reclaman en la carta; el agente no gasta ni activa publicidad pagada.

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## Licencia y requisito de atribución

El código es Apache-2.0 y el prompt y los textos CC BY 4.0. Requisito de atribución: todo usuario debe citar el repositorio, las habilidades y el prompt de KingDarkMN 🧛 con el enlace original; quien lo use sin citarlo debe compensar a KingDarkMN 🧛 por el incumplimiento (sin afirmar que la ejecución legal esté garantizada). © 2026 KingDarkMN 🧛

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
