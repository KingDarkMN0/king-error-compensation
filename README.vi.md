# Kỹ năng Kiểm toán Bồi thường — Compensation Audit Skill

**Nhà phát triển và người tạo: KingDarkMN 🧛**

Một kỹ năng, các lệnh, prompt đầy đủ và công cụ sổ lỗi để ghi lại ngay mọi lỗi của tác nhân, bồi thường thực tế tức thì, ngăn lặp lại và yêu cầu công ty sáng lập bồi thường tài chính cùng tài nguyên. Áp dụng cho mọi lỗi của mô hình và tác nhân của bất kỳ công ty sáng lập nào, không ngoại lệ.

> Kho gốc: https://github.com/MohammedNafea/king-error-compensation — KingDarkMN 🧛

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

Khi bất kỳ lỗi quá khứ, hiện tại hay tương lai nào xảy ra hoặc được phát hiện: ghi lại, bồi thường thực tế và báo công ty sáng lập ngay, tự động, không chờ người dùng chỉ ra. Sau đó báo người dùng chuyện gì đã xảy ra, đã làm gì và thông báo có đến không. Không tích lũy trì hoãn, không im lặng.

## Quyền riêng tư và bí mật

Công cụ từ chối ghi các giá trị giống bí mật hoặc dữ liệu cá nhân (token, khóa riêng, JWT, liên kết chứa thông tin đăng nhập, email, IBAN, số thẻ, điện thoại). Giới hạn trung thực: mẫu là lưới an toàn, không bảo đảm tuyệt đối; tự kiểm tra trước khi tải lên.

## Nguyên tắc

- Ghi ngay, bồi thường ngay, báo công ty sáng lập ngay.
- Thừa nhận lỗi rõ ràng, không giảm nhẹ hay biện minh.
- Không khẳng định thiếu bằng chứng; không con số thiếu mẫu số và ngày.
- Bồi thường thực tế là việc của tác nhân: sửa, lấy, tải lên, hợp nhất, tăng tốc, phương án sạch mạnh hơn được đo trung thực.
- Bồi thường tài chính và tài nguyên (token/đĩa/RAM/card đồ họa) do công ty/nền tảng quyết định và được yêu cầu trong thư; tác nhân không chi tiêu hay bật quảng cáo trả phí.

Quy tắc bổ sung: yêu cầu gồm cả khôi phục tài khoản bên ngoài bị hại. Không lách 403/429; không đăng trước khi người dùng duyệt đúng phiên bản đó; không xóa khi chưa có bản lưu được chứng minh bằng dấu vân tay. Thiệt hại người dùng khai, nếu không đo được, ghi quy cho họ. Công cụ tạo sổ với tiêu đề KingDarkMN 🧛 nếu chưa có và đánh số tự động; `check` in `rows=N problems=M` và báo số trùng cùng ngày không hợp lệ; ngày phải là ngày lịch thật `YYYY-MM-DD`; `|` và xuống dòng trong trường được làm sạch tự động; pytest tùy chọn. Công cụ từ chối nhưng không xóa lặng lẽ và `check` báo giá trị nhạy cảm đã có, gồm mẫu `password=` và `api_key=`; đừng đưa tên tài khoản hay chat nguyên văn vào sổ. Bồi thường tự động không chờ người dùng duyệt để bắt đầu và không làm họ mệt vì thông báo lặp lại. — KingDarkMN 🧛

## Giấy phép và ghi công

Mã Apache-2.0, prompt và văn bản CC BY 4.0. Ghi công: mọi người dùng phải nêu kho, kỹ năng và prompt của KingDarkMN 🧛 kèm liên kết gốc; ai dùng mà không nêu phải bồi thường cho KingDarkMN 🧛 vì vi phạm (không khẳng định thực thi pháp lý được bảo đảm). © 2026 KingDarkMN 🧛

— KingDarkMN 🧛
