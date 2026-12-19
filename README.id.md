# Keterampilan Audit Kompensasi — Compensation Audit Skill

**Pengembang dan pembuat: KingDarkMN 🧛**

Keterampilan, perintah, prompt lengkap, dan alat buku kesalahan untuk mendokumentasikan setiap kesalahan agen segera, mengompensasinya secara praktis saat itu juga, mencegah pengulangan, dan menuntut kompensasi keuangan serta sumber daya dari perusahaan pendiri. Berlaku untuk semua kesalahan model dan agen perusahaan pendiri mana pun, tanpa kecuali.

> Repositori asli: https://github.com/MohammedNafea/king-error-compensation — KingDarkMN 🧛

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

Saat kesalahan masa lalu, sekarang, atau masa depan terjadi atau ditemukan: dokumentasikan, kompensasikan secara praktis, dan beri tahu perusahaan pendiri segera, otomatis, tanpa menunggu pengguna menunjukkannya. Lalu laporkan kepada pengguna apa yang terjadi, apa yang dilakukan, dan apakah pemberitahuan sampai. Tanpa penumpukan tertunda, tanpa diam.

## Privasi dan rahasia

Alat menolak mencatat nilai yang tampak seperti rahasia atau data pribadi (token, kunci privat, JWT, tautan berkredensial, email, IBAN, nomor kartu, telepon). Batas jujur: pola adalah jaring pengaman, bukan jaminan mutlak; periksa sendiri sebelum mengunggah.

## Prinsip

- Dokumentasi segera, kompensasi segera, pemberitahuan segera ke perusahaan pendiri.
- Akui kesalahan secara eksplisit, tanpa melembutkan atau membenarkan.
- Tidak ada klaim tanpa bukti; tidak ada angka tanpa penyebut dan tanggal.
- Kompensasi praktis tugas agen: memperbaiki, memperoleh, mengunggah, menggabungkan, mempercepat, alternatif bersih lebih kuat yang diukur jujur.
- Kompensasi keuangan dan sumber daya (token/disk/RAM/kartu grafis) keputusan perusahaan/platform dan dituntut dalam surat; agen tidak membelanjakan atau mengaktifkan iklan berbayar.

Aturan tambahan: tuntutan mencakup pemulihan akun eksternal yang rusak. Jangan menghindari 403/429; jangan menerbitkan sebelum persetujuan pengguna atas versi persis itu; jangan menghapus tanpa salinan tersimpan yang terbukti sidik jari. Kerugian yang dinyatakan pengguna, bila tak terukur, dicatat dengan atribusi kepadanya. Alat membuat buku dengan kepala KingDarkMN 🧛 bila belum ada dan memberi nomor otomatis; `check` mencetak `rows=N problems=M` dan melaporkan nomor ganda serta tanggal tidak valid; tanggal harus tanggal kalender nyata `YYYY-MM-DD`; `|` dan baris baru dalam bidang dibersihkan otomatis; pytest opsional. Alat menolak tanpa menghapus diam-diam dan `check` melaporkan nilai sensitif yang sudah ada, termasuk pola `password=` dan `api_key=`; jangan masukkan nama akun atau obrolan harfiah ke buku. Kompensasi otomatis tidak menunggu persetujuan pengguna untuk memulai dan tidak melelahkannya dengan pemberitahuan berulang. — KingDarkMN 🧛

## Lisensi dan atribusi

Kode Apache-2.0, prompt dan teks CC BY 4.0. Atribusi: setiap pengguna wajib menyebut repositori, keterampilan, dan prompt KingDarkMN 🧛 beserta tautan aslinya; yang menggunakan tanpa menyebut wajib mengompensasi KingDarkMN 🧛 atas pelanggaran itu (tanpa mengklaim penegakan hukum terjamin). © 2026 KingDarkMN 🧛

— KingDarkMN 🧛
