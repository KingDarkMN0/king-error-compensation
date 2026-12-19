# Tazminat Denetim Becerisi — Compensation Audit Skill

**Geliştirici ve oluşturucu: KingDarkMN 🧛**

Ajan hatalarının her birini anında kaydetmek, derhal pratik olarak telafi etmek, tekrarını önlemek ve kurucu şirketten maddi ve kaynak tazminatı talep etmek için bir beceri, komutlar, eksiksiz bir istem (prompt) ve hata defteri aracı. Herhangi bir kurucu şirketin modellerinin ve ajanlarının tüm hatalarına istisnasız uygulanır; tek bir şirketle sınırlı değildir.

> Orijinal depo: https://github.com/KingDarkMN0/king-error-compensation — KingDarkMN 🧛

## İçerik

| Dosya | Açıklama |
|---|---|
| `SKILL.md` | Becerinin kendisi: ne zaman kullanılır, altı adım, sınırlar, örnek |
| `commands/audit-all.md` | `/audit-all` komutu: hesabın açılışından beri kapsamlı denetim |
| `commands/log-error.md` | `/log-error` komutu: yeni hatayı kaydet ve anında telafi et |
| `commands/compensation-letter.md` | `/compensation-letter` komutu: kurucu şirkete tazminat mektubu |
| `prompts/full-prompt-ar.md` | Arapça eksiksiz istem; herhangi bir ajana yapıştırılabilir |
| `scripts/error_ledger.py` | Hata defteri aracı: ekleme, denetleme, öz test |
| `tests/test_error_ledger.py` | Aracın birim testleri |
| `LICENSE` | Kod Apache-2.0, istem ve metinler CC BY 4.0, KingDarkMN 🧛'a atıf şartıyla |

Diğer diller: [العربية/English](README.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Español](README.es.md) · [हिन्दी](README.hi.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [한국어](README.ko.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md) · [فارسی](README.fa.md) · [اردو](README.ur.md) · [বাংলা](README.bn.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md)

## Gereksinimler

- Python 3.8+, yalnızca standart kütüphane; harici paket, ağ ve anahtar yok.

## Kullanım

Klasörü ajanınızın beceri dizinine kopyalayın veya `prompts/full-prompt-ar.md` dosyasını herhangi bir ajana yapıştırın.

```bash
python3 scripts/error_ledger.py add ERRORS-LEDGER.md \
  --date 2026-12-19 --error "Kaynak/neden: ..." --impact "Sayı ve payda ile etki" \
  --compensation "..." --fix "..." --verification "..." --prevention "..."

python3 scripts/error_ledger.py check ERRORS-LEDGER.md
python3 scripts/error_ledger.py --selftest
python3 -m unittest discover -s tests -v
```

Her satırda yedi zorunlu alan: tarih, hata (kaynak ve nedeniyle), etki, tazminat, düzeltme, doğrulama, tekrar önleme.

## Otomatik tazminat — KingDarkMN 🧛

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## Gizlilik ve gizli bilgiler

Araç, gizli bilgi veya kişisel veriye benzeyen değerleri (belirteçler, özel anahtarlar, JWT, kimlik bilgisi içeren bağlantılar, e-posta, IBAN, kart numaraları, telefonlar) kaydetmeyi reddeder; `check` defterde zaten bulunan böyle değerleri de bildirir. Dürüst sınır: desenler (regex) bir güvenlik ağıdır, mutlak garanti değildir; yüklemeden önce metni kendiniz gözden geçirin.

## İlkeler

- Anında kayıt, anında telafi, kurucu şirkete anında bildirim.
- Hatayı yumuşatmadan ve bahane üretmeden açıkça kabul etmek.
- Kanıtsız iddia yok; paydasız ve tarihsiz sayı yok.
- Pratik telafi ajanın işidir: düzeltme, getirme, yükleme, birleştirme, hızlandırma, daha güçlü temiz oda alternatifi ve dürüst ölçüm.
- Maddi ve kaynak tazminatı (belirteç/disk/RAM/ekran kartı) ile dış hesapların iadesi şirketin/platformun kararıdır ve mektupta talep edilir; ajan harcama yapmaz, ücretli reklam vermez.

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## Lisans ve atıf şartı

Kod Apache-2.0, istem ve metinler CC BY 4.0. Atıf şartı: her kullanıcı KingDarkMN 🧛 deposunu, becerilerini ve istemini orijinal bağlantıyla birlikte belirtmek zorundadır; belirtmeden kullanan, bu ihlal için KingDarkMN 🧛'a tazminat ödemek zorundadır (yasal icranın garanti edildiği iddia edilmez). © 2026 KingDarkMN 🧛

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
