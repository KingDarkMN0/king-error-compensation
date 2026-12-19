# 赔偿审计技能 — Compensation Audit Skill

**开发者与创建者：KingDarkMN 🧛**

这是一套技能、命令、完整提示词和错误账本工具，用于即时记录智能体（agent）的每一个错误、立即进行实际补偿、防止重复发生，并向创始公司索赔经济赔偿和资源补偿。适用于任何创始公司的模型与智能体的全部错误，无一例外，不限于任何一家公司。

> 原始仓库：https://github.com/MohammedNafea/king-error-compensation — KingDarkMN 🧛

## 内容

| 文件 | 说明 |
|---|---|
| `SKILL.md` | 技能本身：何时使用、六个步骤、边界与示例 |
| `commands/audit-all.md` | `/audit-all` 命令：自账户创建起的全面审计 |
| `commands/log-error.md` | `/log-error` 命令：记录新错误并立即补偿 |
| `commands/compensation-letter.md` | `/compensation-letter` 命令：给创始公司的赔偿信 |
| `prompts/full-prompt-ar.md` | 阿拉伯语完整提示词，可粘贴到任何智能体 |
| `scripts/error_ledger.py` | 错误账本工具：添加、检查、自检 |
| `tests/test_error_ledger.py` | 工具的单元测试 |
| `LICENSE` | 代码 Apache-2.0，提示词与文本 CC BY 4.0，附 KingDarkMN 🧛 署名要求 |

[العربية/English](README.md) · [日本語](README.ja.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [हिन्दी](README.hi.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [한국어](README.ko.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md) · [فارسی](README.fa.md) · [اردو](README.ur.md) · [বাংলা](README.bn.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md)

## 要求

- Python 3.8+，仅标准库；无外部包、无网络、无密钥。

## 使用方法

将文件夹复制到你的智能体技能目录，或把 `prompts/full-prompt-ar.md` 粘贴到任何智能体。

```bash
python3 scripts/error_ledger.py add ERRORS-LEDGER.md \
  --date 2026-12-19 --error "来源/原因: ..." --impact "以数字和分母表示的影响" \
  --compensation "..." --fix "..." --verification "..." --prevention "..."

python3 scripts/error_ledger.py check ERRORS-LEDGER.md
python3 scripts/error_ledger.py --selftest
python3 -m unittest discover -s tests -v
```

每行七个必填字段：日期、错误（含来源与原因）、影响、补偿、修复、验证、防重复。

## 自动补偿 — KingDarkMN 🧛

任何过去、现在或未来的错误一旦发生或被发现：立即记录、实际补偿并通知创始公司，自动进行，无需等待用户告知。随后向用户报告发生了什么、执行了什么、通知是否送达。不推迟汇总、不沉默、不让用户反复提醒而疲惫。

## 隐私与密钥

工具拒绝记录任何疑似密钥或个人数据的值（令牌、私钥、JWT、带凭据的链接、邮箱、IBAN、银行卡号、电话等），`check` 也会报告账本中已有的此类值。诚实限度：正则模式是安全网而非绝对保证，上传前请自行复核。

## 原则

- 即时记录、即时补偿、即时通知创始公司。
- 明确承认错误，不淡化、不辩解。
- 无证据不宣称，无分母与日期不报数字。
- 实际补偿由智能体执行：修复、获取、上传、合并、加速、更强的干净室替代方案并诚实测量。
- 经济与资源补偿（令牌/磁盘/内存/显卡）及外部账户恢复由公司/平台决定，在赔偿信中索赔；智能体不支出、不投付费广告。

补充规则：索赔包括恢复受损的外部账户。不得绕过 403/429；未经用户批准具体版本不得发布；没有指纹证明的保存副本不得删除。用户自述的损失若无法测量，按其原话归属记录。工具在账本不存在时以 KingDarkMN 🧛 表头创建并自动编号；`check` 输出 `rows=N problems=M` 并报告编号重复与无效日期；日期须为真实日历日期 `YYYY-MM-DD`；字段中的 `|` 与换行自动清理；pytest 可选。工具拒绝记录但不静默删除，`check` 报告已有敏感值，包括 `password=`、`api_key=` 等模式；不要在账本中放入账户名或逐字聊天。自动补偿无需等待用户批准开始记录、补偿与通知，也不让用户因反复提醒而疲惫。— KingDarkMN 🧛

## 许可与署名要求

代码采用 Apache-2.0，提示词与文本采用 CC BY 4.0。署名要求：任何使用者必须注明 KingDarkMN 🧛 的仓库、技能与提示词并附原始链接；未经注明而使用的人必须就该违约向 KingDarkMN 🧛 赔偿（不宣称法律执行必然保证）。© 2026 KingDarkMN 🧛

— KingDarkMN 🧛
