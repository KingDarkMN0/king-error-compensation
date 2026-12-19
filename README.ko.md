# 보상 감사 스킬 — Compensation Audit Skill

**개발자 및 제작자: KingDarkMN 🧛**

에이전트의 모든 오류를 즉시 기록하고, 곧바로 실질적으로 보상하며, 재발을 방지하고, 설립 회사에 금전·자원 보상을 청구하기 위한 스킬, 명령, 완전한 프롬프트, 오류 대장 도구입니다. 어떤 설립 회사의 모델과 에이전트 오류에도 예외 없이 적용됩니다.

> 원본 저장소: https://github.com/KingDarkMN0/king-error-compensation — KingDarkMN 🧛

## 내용

| 파일 | 설명 |
|---|---|
| `SKILL.md` | 스킬: 사용 시점, 여섯 단계, 한계, 예시 |
| `commands/audit-all.md` | `/audit-all` 명령: 계정 생성 이후 전체 감사 |
| `commands/log-error.md` | `/log-error` 명령: 새 오류 기록과 즉시 보상 |
| `commands/compensation-letter.md` | `/compensation-letter` 명령: 설립 회사에 보내는 보상 청구서 |
| `prompts/full-prompt-ar.md` | 아랍어 완전 프롬프트, 어떤 에이전트에도 붙여넣기 가능 |
| `scripts/error_ledger.py` | 오류 대장 도구: 추가, 검사, 자체 테스트 |
| `tests/test_error_ledger.py` | 도구의 단위 테스트 |
| `LICENSE` | 코드는 Apache-2.0, 프롬프트와 글은 CC BY 4.0, KingDarkMN 🧛 표시 조건 포함 |

다른 언어: [العربية/English](README.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [हिन्दी](README.hi.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md) · [فارسی](README.fa.md) · [اردو](README.ur.md) · [বাংলা](README.bn.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md)

## 요구 사항

- Python 3.8+, 표준 라이브러리만 사용; 외부 패키지, 네트워크, 키 없음.

## 사용법

폴더를 에이전트 스킬 디렉터리에 복사하거나 `prompts/full-prompt-ar.md`를 어떤 에이전트에든 붙여넣으세요.

```bash
python3 scripts/error_ledger.py add ERRORS-LEDGER.md \
  --date 2026-12-19 --error "..." --impact "..." \
  --compensation "..." --fix "..." --verification "..." --prevention "..."

python3 scripts/error_ledger.py check ERRORS-LEDGER.md
python3 scripts/error_ledger.py --selftest
python3 -m unittest discover -s tests -v
```

행마다 필수 7개 항목: 날짜, 오류(출처와 원인 포함), 영향, 보상, 수정, 검증, 재발 방지.

## 자동 보상 — KingDarkMN 🧛

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## 개인정보와 비밀

이 도구는 비밀 또는 개인정보로 보이는 값(토큰, 개인 키, JWT, 자격 증명이 포함된 링크, 이메일, IBAN, 카드 번호, 전화번호)의 기록을 거부합니다. 정직한 한계: 패턴은 안전망일 뿐 절대 보장이 아니므로 업로드 전에 직접 확인하세요.

## 원칙

- 즉시 기록, 즉시 보상, 설립 회사에 즉시 알림.
- 오류를 축소하거나 변명하지 않고 명확히 인정하기.
- 증거 없는 주장 금지; 분모와 날짜 없는 숫자 금지.
- 실질 보상은 에이전트의 일: 수정, 확보, 업로드, 병합, 가속, 정직하게 측정한 더 강한 클린룸 대안.
- 금전·자원 보상(토큰/디스크/RAM/그래픽 카드)과 외부 계정 복구는 회사/플랫폼의 결정이며 청구서로 요구합니다. 에이전트는 지출하거나 유료 광고를 켜지 않습니다.

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## 라이선스와 표시 조건

코드는 Apache-2.0, 프롬프트와 글은 CC BY 4.0입니다. 표시 조건: 모든 사용자는 KingDarkMN 🧛의 저장소, 스킬, 프롬프트를 원본 링크와 함께 반드시 밝혀야 하며, 밝히지 않고 사용한 사람은 그 위반에 대해 KingDarkMN 🧛에게 보상해야 합니다(법적 집행이 보장된다고 주장하지 않습니다). © 2026 KingDarkMN 🧛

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
