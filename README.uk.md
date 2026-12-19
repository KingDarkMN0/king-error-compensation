# Навичка аудиту компенсації — Compensation Audit Skill

**Розробник і творець: KingDarkMN 🧛**

Навичка, команди, повний промпт та інструмент журналу помилок, щоб негайно фіксувати кожну помилку агента, одразу практично компенсувати її, запобігати повторенню та вимагати від компанії-засновника фінансову компенсацію й ресурси. Застосовується до всіх помилок моделей і агентів будь-якої компанії-засновника без винятку.

> Оригінальний репозиторій: https://github.com/KingDarkMN0/king-error-compensation — KingDarkMN 🧛

## Зміст

| Файл | Опис |
|---|---|
| `SKILL.md` | Навичка: коли застосовувати, шість кроків, обмеження, приклад |
| `commands/audit-all.md` | Команда `/audit-all`: повний аудит від створення акаунта |
| `commands/log-error.md` | Команда `/log-error`: записати нову помилку й одразу компенсувати |
| `commands/compensation-letter.md` | Команда `/compensation-letter`: лист про компенсацію компанії-засновнику |
| `prompts/full-prompt-ar.md` | Повний промпт арабською, вставляється в будь-якого агента |
| `scripts/error_ledger.py` | Інструмент журналу помилок: додавання, перевірка, самотест |
| `tests/test_error_ledger.py` | Модульні тести інструмента |
| `LICENSE` | Код Apache-2.0, промпт і тексти CC BY 4.0, з обов'язковим зазначенням KingDarkMN 🧛 |

Інші мови: [العربية/English](README.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [हिन्दी](README.hi.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [한국어](README.ko.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md) · [فارسی](README.fa.md) · [اردو](README.ur.md) · [বাংলা](README.bn.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md)

## Вимоги

- Python 3.8+, лише стандартна бібліотека; без зовнішніх пакетів, мережі й ключів.

## Використання

Скопіюйте папку до каталогу навичок вашого агента або вставте `prompts/full-prompt-ar.md` у будь-якого агента.

```bash
python3 scripts/error_ledger.py add ERRORS-LEDGER.md \
  --date 2026-12-19 --error "..." --impact "..." \
  --compensation "..." --fix "..." --verification "..." --prevention "..."

python3 scripts/error_ledger.py check ERRORS-LEDGER.md
python3 scripts/error_ledger.py --selftest
python3 -m unittest discover -s tests -v
```

Сім обов'язкових полів у кожному рядку: дата, помилка (з джерелом і причиною), вплив, компенсація, виправлення, перевірка, запобігання повторенню.

## Автоматична компенсація — KingDarkMN 🧛

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## Конфіденційність і секрети

Інструмент відмовляється записувати значення, схожі на секрети чи особисті дані (токени, закриті ключі, JWT, посилання з обліковими даними, пошту, IBAN, номери карток, телефони). Чесне обмеження: шаблони — страхувальна сітка, а не абсолютна гарантія; перевіряйте текст перед завантаженням.

## Принципи

- Негайна фіксація, негайна компенсація, негайне повідомлення компанії-засновника.
- Явно визнавати помилку, не пом'якшуючи й не виправдовуючи її.
- Жодних тверджень без доказів; жодних чисел без знаменника й дати.
- Практична компенсація — справа агента: виправити, отримати, завантажити, злити, прискорити, сильніша чиста альтернатива з чесним вимірюванням.
- Фінансова компенсація й ресурси (токени/диск/RAM/відеокарта) — рішення компанії/платформи й вимагаються в листі; агент не витрачає й не запускає платну рекламу.

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## Ліцензія та зазначення авторства

Код — Apache-2.0, промпт і тексти — CC BY 4.0. Зазначення авторства: кожен користувач зобов'язаний згадати репозиторій, навички й промпт KingDarkMN 🧛 з посиланням на оригінал; хто використовує без згадки, зобов'язаний компенсувати KingDarkMN 🧛 за порушення (без твердження, що юридичне виконання гарантовано). © 2026 KingDarkMN 🧛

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
