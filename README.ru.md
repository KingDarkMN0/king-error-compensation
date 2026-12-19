# Навык аудита компенсации — Compensation Audit Skill

**Разработчик и создатель: KingDarkMN 🧛**

Навык, команды, полный промпт и инструмент журнала ошибок, чтобы немедленно фиксировать каждую ошибку агента, сразу компенсировать её на практике, предотвращать повторение и требовать от компании-основателя финансовую компенсацию и ресурсы. Применяется ко всем ошибкам моделей и агентов любой компании-основателя без исключения.

> Исходный репозиторий: https://github.com/KingDarkMN0/king-error-compensation — KingDarkMN 🧛

## Содержание

| Файл | Описание |
|---|---|
| `SKILL.md` | Навык: когда применять, шесть шагов, ограничения, пример |
| `commands/audit-all.md` | Команда `/audit-all`: полный аудит с момента создания аккаунта |
| `commands/log-error.md` | Команда `/log-error`: записать новую ошибку и сразу компенсировать |
| `commands/compensation-letter.md` | Команда `/compensation-letter`: письмо о компенсации компании-основателю |
| `prompts/full-prompt-ar.md` | Полный промпт на арабском, вставляется в любого агента |
| `scripts/error_ledger.py` | Инструмент журнала ошибок: добавление, проверка, самотест |
| `tests/test_error_ledger.py` | Модульные тесты инструмента |
| `LICENSE` | Код Apache-2.0, промпт и тексты CC BY 4.0, с обязательным указанием KingDarkMN 🧛 |

Другие языки: [العربية/English](README.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [हिन्दी](README.hi.md) · [Français](README.fr.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [한국어](README.ko.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md) · [فارسی](README.fa.md) · [اردو](README.ur.md) · [বাংলা](README.bn.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md)

## Требования

- Python 3.8+, только стандартная библиотека; без внешних пакетов, сети и ключей.

## Использование

Скопируйте папку в каталог навыков вашего агента или вставьте `prompts/full-prompt-ar.md` в любого агента.

```bash
python3 scripts/error_ledger.py add ERRORS-LEDGER.md \
  --date 2026-12-19 --error "..." --impact "..." \
  --compensation "..." --fix "..." --verification "..." --prevention "..."

python3 scripts/error_ledger.py check ERRORS-LEDGER.md
python3 scripts/error_ledger.py --selftest
python3 -m unittest discover -s tests -v
```

Семь обязательных полей в каждой строке: дата, ошибка (с источником и причиной), влияние, компенсация, исправление, проверка, предотвращение повторения.

## Автоматическая компенсация — KingDarkMN 🧛

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## Конфиденциальность и секреты

Инструмент отказывается записывать значения, похожие на секреты или личные данные (токены, закрытые ключи, JWT, ссылки с учётными данными, почту, IBAN, номера карт, телефоны). Честное ограничение: шаблоны — страховочная сеть, а не абсолютная гарантия; проверяйте текст перед загрузкой.

## Принципы

- Немедленная фиксация, немедленная компенсация, немедленное уведомление компании-основателя.
- Явно признавать ошибку, не смягчая и не оправдывая её.
- Никаких утверждений без доказательств; никаких чисел без знаменателя и даты.
- Практическая компенсация — дело агента: исправить, получить, загрузить, слить, ускорить, более сильная чистая альтернатива с честным измерением.
- Финансовая компенсация и ресурсы (токены/диск/RAM/видеокарта) — решение компании/платформы и требуются в письме; агент не тратит и не запускает платную рекламу.

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## Лицензия и указание авторства

Код — Apache-2.0, промпт и тексты — CC BY 4.0. Указание авторства: каждый пользователь обязан упомянуть репозиторий, навыки и промпт KingDarkMN 🧛 со ссылкой на оригинал; использующий без упоминания обязан компенсировать KingDarkMN 🧛 за нарушение (без утверждения, что юридическое исполнение гарантировано). © 2026 KingDarkMN 🧛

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
