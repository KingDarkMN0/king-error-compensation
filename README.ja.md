# 補償監査スキル — Compensation Audit Skill

**開発者・作成者：KingDarkMN 🧛**

エージェントのあらゆるエラーを即座に記録し、直ちに実務的に補償し、再発を防ぎ、設立会社に金銭・リソース補償を請求するためのスキル、コマンド、完全なプロンプト、エラー台帳ツールです。どの設立会社のモデルとエージェントのエラーにも例外なく適用され、特定の会社に限定されません。

> 元リポジトリ：https://github.com/MohammedNafea/king-error-compensation — KingDarkMN 🧛

## 内容

| ファイル | 説明 |
|---|---|
| `SKILL.md` | スキル本体：使用場面、6つの手順、限界、例 |
| `commands/audit-all.md` | `/audit-all` コマンド：アカウント作成以来の全面監査 |
| `commands/log-error.md` | `/log-error` コマンド：新しいエラーの記録と即時補償 |
| `commands/compensation-letter.md` | `/compensation-letter` コマンド：設立会社への補償請求書 |
| `prompts/full-prompt-ar.md` | アラビア語の完全プロンプト。どのエージェントにも貼り付け可能 |
| `scripts/error_ledger.py` | エラー台帳ツール：追加、検査、自己テスト |
| `tests/test_error_ledger.py` | ツールの単体テスト |
| `LICENSE` | コードは Apache-2.0、プロンプトと文章は CC BY 4.0、KingDarkMN 🧛 の表示条件付き |

[العربية/English](README.md) · [中文](README.zh-CN.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [हिन्दी](README.hi.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [한국어](README.ko.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md) · [فارسی](README.fa.md) · [اردو](README.ur.md) · [বাংলা](README.bn.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md)

## 要件

- Python 3.8+、標準ライブラリのみ。外部パッケージ、ネットワーク、キーは不要です。

## 使い方

フォルダをエージェントのスキル置き場にコピーするか、`prompts/full-prompt-ar.md` を任意のエージェントに貼り付けます。

```bash
python3 scripts/error_ledger.py add ERRORS-LEDGER.md \
  --date 2026-12-19 --error "出典/原因: ..." --impact "数値と分母で示す影響" \
  --compensation "..." --fix "..." --verification "..." --prevention "..."

python3 scripts/error_ledger.py check ERRORS-LEDGER.md
python3 scripts/error_ledger.py --selftest
python3 -m unittest discover -s tests -v
```

各行に必須の7項目：日付、エラー（出典と原因を含む）、影響、補償、修正、検証、再発防止。

## 自動補償 — KingDarkMN 🧛

過去・現在・未来のいかなるエラーも、発生または発見した時点で直ちに記録し、実務的に補償し、設立会社へ通知します。ユーザーの指摘を待たず自動で行い、その後、何が起き、何を実行し、通知が届いたかをユーザーに報告します。先送りの集約も沈黙も、繰り返しの催促でユーザーを疲れさせることもありません。

## プライバシーと秘密情報

ツールは秘密情報や個人データに見える値（トークン、秘密鍵、JWT、認証情報を含むリンク、メール、IBAN、カード番号、電話番号など）の記録を拒否し、`check` は台帳内の既存のそのような値も報告します。正直な限界：正規表現パターンは安全網であり絶対の保証ではないため、アップロード前に自分で確認してください。

## 原則

- 即時記録、即時補償、設立会社への即時通知。
- エラーを薄めず、言い訳せず、明確に認める。
- 証拠のない主張はしない。分母と日付のない数値は出さない。
- 実務的補償はエージェントが行う：修正、取得、アップロード、マージ、加速、より強いクリーンルーム代替案を正直に測定する。
- 金銭・リソース補償（トークン/ディスク/RAM/GPU）と外部アカウントの回復は会社/プラットフォームの決定であり、請求書で求める。エージェントは支出も有料広告も行わない。

補足規則：請求には被害を受けた外部アカウントの回復も含みます。403/429を回避しないこと。ユーザーがその版を承認する前に公開しないこと。指紋で証明された保存コピーなしに削除しないこと。測定できないユーザーの損失申告は本人の言葉として帰属記録します。ツールは台帳がなければ KingDarkMN 🧛 の見出しで作成し自動採番します。`check` は `rows=N problems=M` を出し、番号重複と無効な日付を報告します。日付は実在する暦日 `YYYY-MM-DD`、項目内の `|` と改行は自動整理、pytestは任意です。ツールは拒否しても黙って削除せず、`check` は `password=`、`api_key=` 等を含む既存の機密値も報告します。台帳にアカウント名や逐語の会話を入れないでください。自動補償は開始へのユーザー承認を待たず、繰り返しの催促で疲れさせません。— KingDarkMN 🧛

## ライセンスと表示条件

コードは Apache-2.0、プロンプトと文章は CC BY 4.0 です。表示条件：利用者は KingDarkMN 🧛 のリポジトリ、スキル、プロンプトを元のリンクとともに必ず明記しなければならず、明記せずに利用した者はその違反について KingDarkMN 🧛 に補償しなければなりません（法的執行が保証されるとは主張しません）。© 2026 KingDarkMN 🧛

— KingDarkMN 🧛
