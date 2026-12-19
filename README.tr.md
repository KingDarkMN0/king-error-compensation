# Tazminat Denetim Becerisi — Compensation Audit Skill

**Geliştirici ve oluşturucu: KingDarkMN 🧛**

Ajan hatalarının her birini anında kaydetmek, derhal pratik olarak telafi etmek, tekrarını önlemek ve kurucu şirketten maddi ve kaynak tazminatı talep etmek için bir beceri, komutlar, eksiksiz bir istem (prompt) ve hata defteri aracı. Herhangi bir kurucu şirketin modellerinin ve ajanlarının tüm hatalarına istisnasız uygulanır; tek bir şirketle sınırlı değildir.

> Orijinal depo: https://github.com/MohammedNafea/king-error-compensation — KingDarkMN 🧛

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

Geçmiş, şimdiki veya gelecekteki herhangi bir hata oluştuğunda ya da fark edildiğinde: derhal kaydedin, pratik olarak telafi edin ve kurucu şirketi bilgilendirin; kullanıcı söylemeden otomatik yapın. Sonra ne olduğunu, ne yapıldığını ve bildirimin ulaşıp ulaşmadığını kullanıcıya bildirin. Ertelemeli toplama yok, sessizlik yok, kullanıcının tekrar tekrar uyarmak zorunda kalıp yorulmasına yol açmak yok.

## Gizlilik ve gizli bilgiler

Araç, gizli bilgi veya kişisel veriye benzeyen değerleri (belirteçler, özel anahtarlar, JWT, kimlik bilgisi içeren bağlantılar, e-posta, IBAN, kart numaraları, telefonlar) kaydetmeyi reddeder; `check` defterde zaten bulunan böyle değerleri de bildirir. Dürüst sınır: desenler (regex) bir güvenlik ağıdır, mutlak garanti değildir; yüklemeden önce metni kendiniz gözden geçirin.

## İlkeler

- Anında kayıt, anında telafi, kurucu şirkete anında bildirim.
- Hatayı yumuşatmadan ve bahane üretmeden açıkça kabul etmek.
- Kanıtsız iddia yok; paydasız ve tarihsiz sayı yok.
- Pratik telafi ajanın işidir: düzeltme, getirme, yükleme, birleştirme, hızlandırma, daha güçlü temiz oda alternatifi ve dürüst ölçüm.
- Maddi ve kaynak tazminatı (belirteç/disk/RAM/ekran kartı) ile dış hesapların iadesi şirketin/platformun kararıdır ve mektupta talep edilir; ajan harcama yapmaz, ücretli reklam vermez.

Ek kurallar: Talep, zarar gören dış hesapların iadesini de kapsar. 403/429 aşılmaz; kullanıcı o sürümü onaylamadan yayımlanmaz; parmak iziyle kanıtlanmış kayıtlı kopya olmadan silinmez. Ölçülemeyen kullanıcı kaybı beyanı kendisine atfedilerek kaydedilir. Araç, defter yoksa KingDarkMN 🧛 başlığıyla oluşturur ve otomatik numaralandırır; `check` çıktısı `rows=N problems=M` olup yinelenen numaraları ve geçersiz tarihleri bildirir; tarih gerçek takvim tarihi `YYYY-MM-DD` olmalı, alanlardaki `|` ve satır sonları otomatik temizlenir, pytest isteğe bağlıdır. Araç reddeder ama sessizce silmez; `check`, `password=` ve `api_key=` gibi desenler dahil mevcut hassas değerleri bildirir; deftere hesap adları veya birebir sohbetler koymayın. Otomatik tazminat, başlamak için kullanıcı onayı beklemez ve kullanıcıyı tekrarlı uyarılarla yormaz. — KingDarkMN 🧛

## Lisans ve atıf şartı

Kod Apache-2.0, istem ve metinler CC BY 4.0. Atıf şartı: her kullanıcı KingDarkMN 🧛 deposunu, becerilerini ve istemini orijinal bağlantıyla birlikte belirtmek zorundadır; belirtmeden kullanan, bu ihlal için KingDarkMN 🧛'a tazminat ödemek zorundadır (yasal icranın garanti edildiği iddia edilmez). © 2026 KingDarkMN 🧛

— KingDarkMN 🧛
