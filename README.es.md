# Habilidad de Auditoría de Compensación — Compensation Audit Skill

**Desarrollador y creador: KingDarkMN 🧛**

Una habilidad, comandos, un prompt completo y una herramienta de registro de errores para documentar cada error de un agente de inmediato, compensarlo en la práctica al instante, evitar que se repita y reclamar a la empresa fundadora compensación económica y de recursos. Se aplica a todos los errores de los modelos y agentes de cualquier empresa fundadora, sin excepción, y no se limita a una sola empresa.

> Repositorio original: https://github.com/MohammedNafea/king-error-compensation — KingDarkMN 🧛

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

Cuando ocurra o se descubra cualquier error pasado, presente o futuro: documéntalo, compénsalo en la práctica y avisa a la empresa fundadora de inmediato, automáticamente y sin esperar a que el usuario lo señale. Después informa al usuario de lo ocurrido, lo ejecutado y si el aviso llegó. Sin acumulación diferida, sin silencio y sin agotar al usuario obligándole a avisar una y otra vez.

## Privacidad y secretos

La herramienta rechaza registrar valores que parezcan secretos o datos personales (tokens, claves privadas, JWT, enlaces con credenciales, correo, IBAN, números de tarjeta, teléfonos), y `check` también informa de esos valores si ya están en el registro. Límite honesto: los patrones (regex) son una red de seguridad, no una garantía absoluta; revisa el texto antes de subirlo.

## Principios

- Documentación inmediata, compensación inmediata y aviso inmediato a la empresa fundadora.
- Reconocer el error explícitamente, sin suavizarlo ni justificarlo.
- Ninguna afirmación sin prueba; ningún número sin denominador y fecha.
- La compensación práctica es tarea del agente: corregir, obtener, subir, fusionar, acelerar y ofrecer una alternativa limpia más fuerte, medida con honestidad.
- La compensación económica y de recursos (tokens/disco/RAM/tarjeta gráfica) y la recuperación de cuentas externas dependen de la empresa/plataforma y se reclaman en la carta; el agente no gasta ni activa publicidad pagada.

Reglas adicionales: la reclamación incluye recuperar cuentas externas dañadas. No se eluden 403/429; no se publica sin aprobación del usuario de esa versión exacta; no se borra sin copia guardada probada por huella. La pérdida declarada por el usuario, si no puede medirse, se registra atribuida a él. La herramienta crea el registro con encabezado KingDarkMN 🧛 si no existe y numera automáticamente; `check` imprime `rows=N problems=M` e informa de numeración duplicada y fechas inválidas; la fecha debe ser real `YYYY-MM-DD`; `|` y saltos de línea en campos se limpian automáticamente; pytest es opcional. La herramienta rechaza sin borrar en silencio y `check` informa de valores sensibles ya presentes, incluidos patrones `password=` y `api_key=`; no pongas nombres de cuentas ni chats literales en el registro. La compensación automática no espera aprobación del usuario para empezar ni lo agota con avisos repetidos. — KingDarkMN 🧛

## Licencia y requisito de atribución

El código es Apache-2.0 y el prompt y los textos CC BY 4.0. Requisito de atribución: todo usuario debe citar el repositorio, las habilidades y el prompt de KingDarkMN 🧛 con el enlace original; quien lo use sin citarlo debe compensar a KingDarkMN 🧛 por el incumplimiento (sin afirmar que la ejecución legal esté garantizada). © 2026 KingDarkMN 🧛

— KingDarkMN 🧛
