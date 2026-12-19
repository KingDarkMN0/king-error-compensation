# क्षतिपूर्ति ऑडिट कौशल — Compensation Audit Skill

**विकासकर्ता और निर्माता: KingDarkMN 🧛**

एजेंट की हर गलती को तुरंत दर्ज करने, तत्काल व्यावहारिक क्षतिपूर्ति करने, पुनरावृत्ति रोकने और संस्थापक कंपनी से आर्थिक व संसाधन क्षतिपूर्ति माँगने के लिए एक कौशल, कमांड, पूर्ण प्रॉम्प्ट और त्रुटि-बही उपकरण। यह किसी भी संस्थापक कंपनी के मॉडलों और एजेंटों की सभी गलतियों पर बिना अपवाद लागू होता है।

> मूल भंडार: https://github.com/KingDarkMN0/king-error-compensation — KingDarkMN 🧛

## सामग्री

| फ़ाइल | विवरण |
|---|---|
| `SKILL.md` | कौशल: कब उपयोग करें, छह चरण, सीमाएँ, उदाहरण |
| `commands/audit-all.md` | `/audit-all` कमांड: खाता बनने से अब तक का पूर्ण ऑडिट |
| `commands/log-error.md` | `/log-error` कमांड: नई गलती दर्ज करें और तुरंत क्षतिपूर्ति करें |
| `commands/compensation-letter.md` | `/compensation-letter` कमांड: संस्थापक कंपनी को क्षतिपूर्ति पत्र |
| `prompts/full-prompt-ar.md` | अरबी में पूर्ण प्रॉम्प्ट, किसी भी एजेंट में चिपकाएँ |
| `scripts/error_ledger.py` | त्रुटि-बही उपकरण: जोड़ना, जाँचना, स्व-परीक्षण |
| `tests/test_error_ledger.py` | उपकरण के यूनिट परीक्षण |
| `LICENSE` | कोड Apache-2.0, प्रॉम्प्ट व पाठ CC BY 4.0, KingDarkMN 🧛 श्रेय शर्त सहित |

अन्य भाषाएँ: [العربية/English](README.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [한국어](README.ko.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md) · [فارسی](README.fa.md) · [اردو](README.ur.md) · [বাংলা](README.bn.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md)

## आवश्यकताएँ

- Python 3.8+, केवल मानक लाइब्रेरी; कोई बाहरी पैकेज, नेटवर्क या कुंजी नहीं।

## उपयोग

फ़ोल्डर को अपने एजेंट के कौशल निर्देशिका में कॉपी करें, या `prompts/full-prompt-ar.md` किसी भी एजेंट में चिपकाएँ।

```bash
python3 scripts/error_ledger.py add ERRORS-LEDGER.md \
  --date 2026-12-19 --error "..." --impact "..." \
  --compensation "..." --fix "..." --verification "..." --prevention "..."

python3 scripts/error_ledger.py check ERRORS-LEDGER.md
python3 scripts/error_ledger.py --selftest
python3 -m unittest discover -s tests -v
```

हर पंक्ति में सात अनिवार्य क्षेत्र: तिथि, गलती (स्रोत व कारण सहित), प्रभाव, क्षतिपूर्ति, सुधार, सत्यापन, पुनरावृत्ति-रोक।

## स्वचालित क्षतिपूर्ति — KingDarkMN 🧛

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## गोपनीयता और रहस्य

उपकरण रहस्य या व्यक्तिगत डेटा जैसी दिखने वाली मानों (टोकन, निजी कुंजियाँ, JWT, क्रेडेंशियल वाले लिंक, ईमेल, IBAN, कार्ड नंबर, फ़ोन) को दर्ज करने से इनकार करता है। ईमानदार सीमा: पैटर्न सुरक्षा-जाल हैं, पूर्ण गारंटी नहीं; अपलोड से पहले स्वयं जाँचें।

## सिद्धांत

- तुरंत दर्ज, तुरंत क्षतिपूर्ति, संस्थापक कंपनी को तुरंत सूचना।
- गलती को बिना हल्का किए या बहाना बनाए स्पष्ट स्वीकार करें।
- बिना प्रमाण दावा नहीं; बिना हर और तिथि संख्या नहीं।
- व्यावहारिक क्षतिपूर्ति एजेंट का काम है: सुधार, लाना, अपलोड, मर्ज, गति, ईमानदारी से मापा गया मज़बूत स्वच्छ-विकल्प।
- आर्थिक व संसाधन क्षतिपूर्ति (टोकन/डिस्क/RAM/ग्राफ़िक्स कार्ड) कंपनी/मंच का निर्णय है और पत्र में माँगी जाती है; एजेंट खर्च या सशुल्क विज्ञापन नहीं करता।

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## लाइसेंस और श्रेय शर्त

कोड Apache-2.0, प्रॉम्प्ट व पाठ CC BY 4.0। श्रेय शर्त: हर उपयोगकर्ता को KingDarkMN 🧛 के भंडार, कौशल और प्रॉम्प्ट का मूल लिंक सहित उल्लेख करना होगा; बिना उल्लेख उपयोग करने वाले को इस उल्लंघन के लिए KingDarkMN 🧛 को क्षतिपूर्ति देनी होगी (कानूनी प्रवर्तन की गारंटी का दावा नहीं)। © 2026 KingDarkMN 🧛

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
