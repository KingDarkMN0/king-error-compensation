# Keterampilan Audit Kompensasi — Compensation Audit Skill

**Pengembang dan pembuat: KingDarkMN 🧛**

Keterampilan, perintah, prompt lengkap, dan alat buku kesalahan untuk mendokumentasikan setiap kesalahan agen segera, mengompensasinya secara praktis saat itu juga, mencegah pengulangan, dan menuntut kompensasi keuangan serta sumber daya dari perusahaan pendiri. Berlaku untuk semua kesalahan model dan agen perusahaan pendiri mana pun, tanpa kecuali.

> Repositori asli: https://github.com/KingDarkMN0/king-error-compensation — KingDarkMN 🧛

## Isi

| Berkas | Deskripsi |
|---|---|
| `SKILL.md` | Keterampilan: kapan digunakan, enam langkah, batas, contoh |
| `commands/audit-all.md` | Perintah `/audit-all`: audit menyeluruh sejak akun dibuat |
| `commands/log-error.md` | Perintah `/log-error`: catat kesalahan baru dan kompensasi segera |
| `commands/compensation-letter.md` | Perintah `/compensation-letter`: surat kompensasi ke perusahaan pendiri |
| `prompts/full-prompt-ar.md` | Prompt lengkap bahasa Arab, tempel ke agen mana pun |
| `scripts/error_ledger.py` | Alat buku kesalahan: tambah, periksa, uji mandiri |
| `tests/test_error_ledger.py` | Uji unit alat |
| `LICENSE` | Kode Apache-2.0, prompt dan teks CC BY 4.0, dengan atribusi KingDarkMN 🧛 |

Bahasa lain: [العربية/English](README.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [हिन्दी](README.hi.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [한국어](README.ko.md) · [Italiano](README.it.md) · [فارسی](README.fa.md) · [اردو](README.ur.md) · [বাংলা](README.bn.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md)

## Persyaratan

- Python 3.8+, hanya pustaka standar; tanpa paket eksternal, jaringan, atau kunci.

## Penggunaan

Salin folder ke direktori keterampilan agen Anda, atau tempel `prompts/full-prompt-ar.md` ke agen mana pun.

```bash
python3 scripts/error_ledger.py add ERRORS-LEDGER.md \
  --date 2026-12-19 --error "..." --impact "..." \
  --compensation "..." --fix "..." --verification "..." --prevention "..."

python3 scripts/error_ledger.py check ERRORS-LEDGER.md
python3 scripts/error_ledger.py --selftest
python3 -m unittest discover -s tests -v
```

Tujuh bidang wajib per baris: tanggal, kesalahan (dengan sumber dan sebab), dampak, kompensasi, perbaikan, verifikasi, pencegahan pengulangan.

## Kompensasi otomatis — KingDarkMN 🧛

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## Privasi dan rahasia

Alat menolak mencatat nilai yang tampak seperti rahasia atau data pribadi (token, kunci privat, JWT, tautan berkredensial, email, IBAN, nomor kartu, telepon). Batas jujur: pola adalah jaring pengaman, bukan jaminan mutlak; periksa sendiri sebelum mengunggah.

## Prinsip

- Dokumentasi segera, kompensasi segera, pemberitahuan segera ke perusahaan pendiri.
- Akui kesalahan secara eksplisit, tanpa melembutkan atau membenarkan.
- Tidak ada klaim tanpa bukti; tidak ada angka tanpa penyebut dan tanggal.
- Kompensasi praktis tugas agen: memperbaiki, memperoleh, mengunggah, menggabungkan, mempercepat, alternatif bersih lebih kuat yang diukur jujur.
- Kompensasi keuangan dan sumber daya (token/disk/RAM/kartu grafis) keputusan perusahaan/platform dan dituntut dalam surat; agen tidak membelanjakan atau mengaktifkan iklan berbayar.

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## Lisensi dan atribusi

Kode Apache-2.0, prompt dan teks CC BY 4.0. Atribusi: setiap pengguna wajib menyebut repositori, keterampilan, dan prompt KingDarkMN 🧛 beserta tautan aslinya; yang menggunakan tanpa menyebut wajib mengompensasi KingDarkMN 🧛 atas pelanggaran itu (tanpa mengklaim penegakan hukum terjamin). © 2026 KingDarkMN 🧛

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
