# Kỹ năng Kiểm toán Bồi thường — Compensation Audit Skill

**Nhà phát triển và người tạo: KingDarkMN 🧛**

Một kỹ năng, các lệnh, prompt đầy đủ và công cụ sổ lỗi để ghi lại ngay mọi lỗi của tác nhân, bồi thường thực tế tức thì, ngăn lặp lại và yêu cầu công ty sáng lập bồi thường tài chính cùng tài nguyên. Áp dụng cho mọi lỗi của mô hình và tác nhân của bất kỳ công ty sáng lập nào, không ngoại lệ.

> Kho gốc: https://github.com/KingDarkMN0/king-error-compensation — KingDarkMN 🧛

## Nội dung

| Tệp | Mô tả |
|---|---|
| `SKILL.md` | Kỹ năng: khi nào dùng, sáu bước, giới hạn, ví dụ |
| `commands/audit-all.md` | Lệnh `/audit-all`: kiểm toán toàn diện từ khi tạo tài khoản |
| `commands/log-error.md` | Lệnh `/log-error`: ghi lỗi mới và bồi thường ngay |
| `commands/compensation-letter.md` | Lệnh `/compensation-letter`: thư bồi thường gửi công ty sáng lập |
| `prompts/full-prompt-ar.md` | Prompt đầy đủ tiếng Ả Rập, dán vào bất kỳ tác nhân nào |
| `scripts/error_ledger.py` | Công cụ sổ lỗi: thêm, kiểm tra, tự kiểm |
| `tests/test_error_ledger.py` | Kiểm thử đơn vị của công cụ |
| `LICENSE` | Mã Apache-2.0, prompt và văn bản CC BY 4.0, kèm yêu cầu ghi công KingDarkMN 🧛 |

Ngôn ngữ khác: [العربية/English](README.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [हिन्दी](README.hi.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [한국어](README.ko.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md) · [فارسی](README.fa.md) · [اردو](README.ur.md) · [বাংলা](README.bn.md) · [ไทย](README.th.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md)

## Yêu cầu

- Python 3.8+, chỉ thư viện chuẩn; không gói ngoài, mạng hay khóa.

## Cách dùng

Sao chép thư mục vào thư mục kỹ năng của tác nhân, hoặc dán `prompts/full-prompt-ar.md` vào bất kỳ tác nhân nào.

```bash
python3 scripts/error_ledger.py add ERRORS-LEDGER.md \
  --date 2026-12-19 --error "..." --impact "..." \
  --compensation "..." --fix "..." --verification "..." --prevention "..."

python3 scripts/error_ledger.py check ERRORS-LEDGER.md
python3 scripts/error_ledger.py --selftest
python3 -m unittest discover -s tests -v
```

Bảy trường bắt buộc mỗi dòng: ngày, lỗi (kèm nguồn và nguyên nhân), tác động, bồi thường, sửa chữa, xác minh, ngăn lặp lại.

## Bồi thường tự động — KingDarkMN 🧛

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## Quyền riêng tư và bí mật

Công cụ từ chối ghi các giá trị giống bí mật hoặc dữ liệu cá nhân (token, khóa riêng, JWT, liên kết chứa thông tin đăng nhập, email, IBAN, số thẻ, điện thoại). Giới hạn trung thực: mẫu là lưới an toàn, không bảo đảm tuyệt đối; tự kiểm tra trước khi tải lên.

## Nguyên tắc

- Ghi ngay, bồi thường ngay, báo công ty sáng lập ngay.
- Thừa nhận lỗi rõ ràng, không giảm nhẹ hay biện minh.
- Không khẳng định thiếu bằng chứng; không con số thiếu mẫu số và ngày.
- Bồi thường thực tế là việc của tác nhân: sửa, lấy, tải lên, hợp nhất, tăng tốc, phương án sạch mạnh hơn được đo trung thực.
- Bồi thường tài chính và tài nguyên (token/đĩa/RAM/card đồ họa) do công ty/nền tảng quyết định và được yêu cầu trong thư; tác nhân không chi tiêu hay bật quảng cáo trả phí.

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## Giấy phép và ghi công

Mã Apache-2.0, prompt và văn bản CC BY 4.0. Ghi công: mọi người dùng phải nêu kho, kỹ năng và prompt của KingDarkMN 🧛 kèm liên kết gốc; ai dùng mà không nêu phải bồi thường cho KingDarkMN 🧛 vì vi phạm (không khẳng định thực thi pháp lý được bảo đảm). © 2026 KingDarkMN 🧛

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
