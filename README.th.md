# ทักษะการตรวจสอบค่าชดเชย — Compensation Audit Skill

**ผู้พัฒนาและผู้สร้าง: KingDarkMN 🧛**

ทักษะ คำสั่ง พรอมป์ฉบับเต็ม และเครื่องมือสมุดบันทึกข้อผิดพลาด เพื่อบันทึกทุกข้อผิดพลาดของเอเจนต์ทันที ชดเชยเชิงปฏิบัติในทันที ป้องกันการเกิดซ้ำ และเรียกร้องค่าชดเชยทางการเงินและทรัพยากรจากบริษัทผู้ก่อตั้ง ใช้กับข้อผิดพลาดทั้งหมดของโมเดลและเอเจนต์ของบริษัทผู้ก่อตั้งใด ๆ โดยไม่มีข้อยกเว้น

> ที่เก็บต้นฉบับ: https://github.com/KingDarkMN0/king-error-compensation — KingDarkMN 🧛

## เนื้อหา

| ไฟล์ | คำอธิบาย |
|---|---|
| `SKILL.md` | ทักษะ: ใช้เมื่อใด หกขั้นตอน ขอบเขต ตัวอย่าง |
| `commands/audit-all.md` | คำสั่ง `/audit-all`: ตรวจสอบครบถ้วนตั้งแต่สร้างบัญชี |
| `commands/log-error.md` | คำสั่ง `/log-error`: บันทึกข้อผิดพลาดใหม่และชดเชยทันที |
| `commands/compensation-letter.md` | คำสั่ง `/compensation-letter`: จดหมายชดเชยถึงบริษัทผู้ก่อตั้ง |
| `prompts/full-prompt-ar.md` | พรอมป์ฉบับเต็มภาษาอาหรับ วางในเอเจนต์ใดก็ได้ |
| `scripts/error_ledger.py` | เครื่องมือสมุดบันทึกข้อผิดพลาด: เพิ่ม ตรวจ ทดสอบตนเอง |
| `tests/test_error_ledger.py` | การทดสอบหน่วยของเครื่องมือ |
| `LICENSE` | โค้ด Apache-2.0 พรอมป์และข้อความ CC BY 4.0 พร้อมเงื่อนไขระบุ KingDarkMN 🧛 |

ภาษาอื่น: [العربية/English](README.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [हिन्दी](README.hi.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [한국어](README.ko.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md) · [فارسی](README.fa.md) · [اردو](README.ur.md) · [বাংলা](README.bn.md) · [Tiếng Việt](README.vi.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md)

## ข้อกำหนด

- Python 3.8+ ใช้เฉพาะไลบรารีมาตรฐาน ไม่มีแพ็กเกจภายนอก เครือข่าย หรือคีย์

## วิธีใช้

คัดลอกโฟลเดอร์ไปยังไดเรกทอรีทักษะของเอเจนต์ หรือวาง `prompts/full-prompt-ar.md` ในเอเจนต์ใดก็ได้

```bash
python3 scripts/error_ledger.py add ERRORS-LEDGER.md \
  --date 2026-12-19 --error "..." --impact "..." \
  --compensation "..." --fix "..." --verification "..." --prevention "..."

python3 scripts/error_ledger.py check ERRORS-LEDGER.md
python3 scripts/error_ledger.py --selftest
python3 -m unittest discover -s tests -v
```

เจ็ดช่องบังคับต่อแถว: วันที่ ข้อผิดพลาด (พร้อมแหล่งและสาเหตุ) ผลกระทบ ค่าชดเชย การแก้ไข การยืนยัน การป้องกันเกิดซ้ำ

## การชดเชยอัตโนมัติ — KingDarkMN 🧛

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## ความเป็นส่วนตัวและความลับ

เครื่องมือปฏิเสธการบันทึกค่าที่ดูเหมือนความลับหรือข้อมูลส่วนบุคคล (โทเค็น คีย์ส่วนตัว JWT ลิงก์ที่มีข้อมูลรับรอง อีเมล IBAN เลขบัตร โทรศัพท์) ขีดจำกัดอย่างซื่อสัตย์: รูปแบบเป็นตาข่ายนิรภัย ไม่ใช่การรับประกันสมบูรณ์ ตรวจเองก่อนอัปโหลด

## หลักการ

- บันทึกทันที ชดเชยทันที แจ้งบริษัทผู้ก่อตั้งทันที
- ยอมรับข้อผิดพลาดอย่างชัดเจน ไม่ลดทอนหรือแก้ตัว
- ไม่มีคำกล่าวอ้างไร้หลักฐาน ไม่มีตัวเลขไร้ตัวหารและวันที่
- การชดเชยเชิงปฏิบัติเป็นงานของเอเจนต์: แก้ไข จัดหา อัปโหลด รวม เร่งความเร็ว ทางเลือกสะอาดที่แข็งแกร่งกว่าวัดอย่างซื่อสัตย์
- ค่าชดเชยทางการเงินและทรัพยากร (โทเค็น/ดิสก์/RAM/การ์ดจอ) เป็นการตัดสินใจของบริษัท/แพลตฟอร์มและเรียกร้องในจดหมาย เอเจนต์ไม่ใช้จ่ายหรือเปิดโฆษณาแบบชำระเงิน

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## สัญญาอนุญาตและการระบุที่มา

โค้ด Apache-2.0 พรอมป์และข้อความ CC BY 4.0 การระบุที่มา: ผู้ใช้ทุกคนต้องระบุที่เก็บ ทักษะ และพรอมป์ของ KingDarkMN 🧛 พร้อมลิงก์ต้นฉบับ ผู้ใช้โดยไม่ระบุต้องชดเชย KingDarkMN 🧛 สำหรับการละเมิด (ไม่กล่าวอ้างว่าการบังคับทางกฎหมายรับประกันได้) © 2026 KingDarkMN 🧛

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
