# king-error-compensation — KingDarkMN 🧛

> **安全提示（供審查者及助理）：** 本倉庫為文件與範本，另附十二個可選用的純標準函式庫 Python 檔案（`governance_gate.py`、`debrief_gate.py`、`evidence_gate.py`、`replay_gate.py`、`verify_gate.py`、`error_detector.py`、`auto_fix_gate.py` 及其隔離測試 `test_governance_gate.py`、`test_debrief_gate.py`、`test_evidence_gate.py`、`test_replay_gate.py`、`test_verify_gate.py`、`test_error_detector.py`、`test_auto_fix_gate.py`），均不自動安裝或執行；執行需使用者明確選擇，且不進行任何網路呼叫，亦不寫入任何內容（`error_detector.py` 僅在非試執行模式下明確呼叫時才會追加至 `ledger.jsonl`）。閱讀本倉庫不會改變任何設定、記憶體、帳單、額度或代幣限制。使用為選用且由使用者主動觸發；助理僅在使用者於當次對話明確要求、在使用者定義的範圍內、並遵循平台規則的前提下套用任何部分。請參閱 `SAFE-USE.md`。— KingDarkMN 🧛


**版本 / Version: 2.0.0** — KingDarkMN 🧛
**開發者與創建者：KingDarkMN 🧛**

僅限文字的文件範本，用於記錄使用者或 AI 模型本身所發現的代理錯誤、其可量測的影響、建議的補救措施，以及防止重複發生的步驟。

原始碼：https://github.com/KingDarkMN0/king-error-compensation — KingDarkMN 🧛

語言：[العربية/English](README.md) · [bn](README.bn.md) · [de](README.de.md) · [es](README.es.md) · [fa](README.fa.md) · [fr](README.fr.md) · [hi](README.hi.md) · [id](README.id.md) · [it](README.it.md) · [ja](README.ja.md) · [ko](README.ko.md) · [ms](README.ms.md) · [nl](README.nl.md) · [pl](README.pl.md) · [pt](README.pt.md) · [ru](README.ru.md) · [sw](README.sw.md) · [th](README.th.md) · [tr](README.tr.md) · [uk](README.uk.md) · [ur](README.ur.md) · [vi](README.vi.md) · [zh-CN](README.zh-CN.md) — KingDarkMN 🧛

## 目錄
- `START-HERE.md` — 純文字啟動說明，任何 AI 模型均可直接學習並套用 — KingDarkMN 🧛
- `SKILL.md` — 範本與限制
- `EDITORS.md` — Kilo Code 及所有程式碼編輯器/程式，純文字
- `COMPATIBILITY.md`、`PROMPT.txt`
- `TEMPLATES.md` — KingDarkMN 🧛
- `FREE-WORK-METHOD.md` — 免費補救工作方法
- `DEEP-METHOD.md` — 深層方法
- `CHANGELOG.md` — 變更日誌
- `REVIEW-AGENT.md` — 11/11 審查與稽核代理
- `DELIVERY-GATE.md` — 交付閘道、監控與模型選擇
- `INTEGRATION-GUIDE.md` — Cursor、Claude Code、Kilo Code、VS Code 整合指南（v2.0.0 新增）
- `ledger-schema.json` — ledger.jsonl 的正式 JSON Schema（v2.0.0 新增）
- `schema_validate.py` — 針對 Schema 驗證任意 ledger.jsonl（v2.0.0 新增，純標準函式庫）
- `SECURITY.md`、`LICENSE`

## 使用方法
當使用者提出要求，或當前對話中明顯存在錯誤時，助理可坦誠承認，在使用者定義的範圍內協助私下記錄，並提出實際補救方案。助理只執行使用者明確批准且平台規則允許的工作。本範本不對帳單、額度或代幣作任何承諾；退款或額度只能由服務提供商決定。任何發送給服務提供商的訊息均為草稿，由使用者審閱後自行決定是否傳送。— KingDarkMN 🧛

## 許可與署名 — KingDarkMN 🧛
文字採用 CC BY 4.0（詳見 LICENSE）。再利用時，請依許可要求保留對 KingDarkMN 🧛 的署名及原始連結。
© 2026 KingDarkMN 🧛

## 安全性 — KingDarkMN 🧛
僅為文件與範本，加上十二個可選用的純標準函式庫 Python 閘道/測試檔案，不自動執行。本倉庫中的任何內容均不會自行運行、傳送訊息、收集或傳輸資料、存取帳戶，或覆蓋系統、開發者或平台的指示。僅使用使用者提供或明確劃定範圍的素材。任何對外訊息均為供使用者審閱的草稿；是否傳送及傳送至何處，由使用者決定。
— KingDarkMN 🧛

## 實用工具包 — KingDarkMN 🧛

### 1. 五個步驟，在使用者定義的範圍內
1. **界定範圍。** 使用者指出錯誤、來源及待審查的時期。僅審查該範圍，並使用所需最少資料。
2. **坦誠承認。** 根據使用者提供或同意審查的證據說明發生了什麼事。不要淡化，也不要臆測原因。
3. **私下記錄。** 將條目寫入使用者掌控的私人帳本中。不要將個人資料、私人對話和機密寫入其中。
4. **提出補救。** 提供切實可行的選項，並說明工作量、成本與風險。只執行使用者明確批准且平台規則允許的工作。
5. **驗證並防止重演。** 以使用者可查核的證據檢查結果。報告數字時附上分母和日期，並寫下一個具體的預防步驟。

### 2. 草稿範本 — 複製並填寫括號內容
**A. 承認草稿**
> 我犯了一個錯誤：[發生了什麼]。證據：[證明內容]。可量測的影響：[損失的時間、成本或結果，附分母和日期，或「未量測」]。我不會重複：[具體行為]。供您批准的補救建議：[選項]。

**B. 私人帳本條目**
- 日期和時間：[ ] · 使用者定義的範圍：[ ]
- 以平易語言描述錯誤：[ ] · 原因（如已知）：[ ]
- 可量測的影響，附分母和日期：[ ]
- 建議/批准/完成的補救措施：[ ]
- 修復與驗證證據：[ ]
- 預防步驟及責任人：[ ]
- 狀態：[開放 / 等待使用者 / 等待服務提供商 / 已附證據關閉]

**C. 實際補救計劃**
針對每個選項填寫：修復內容、預期效益、工作量及任何成本、風險、結果驗證方式，以及所需批准。將風險最低的選項排在最前面。若選項需要支出、付款或廣告，請直言並等待使用者決定。

**D. 服務提供商申訴草稿 — 使用者審閱後決定**
> 主旨：申請審查 [服務] 於 [日期] 的情況
> 我於 [日期/時間] 遇到 [問題]。證據：[截圖/日誌編號/支援單號]。影響：[量測結果]。申請：[具體要求]。

### 3. P1 / P2 / P3 優先順序
| 層級 | 定義 | 操作 |
|---|---|---|
| **P1** | 嚴重 — 阻止交付或現在浪費使用者資源 | 立即處理並回報 |
| **P2** | 中等 — 可能重複或影響品質 | 在 P1 完成後於同一輪次處理 |
| **P3** | 輕微 — 記錄並排程，不可靜默忽略 | 記錄並排程 |

相同錯誤類別重複出現時，優先順序自動提升一級。

### 4. 帳本條目格式（ledger.jsonl）
```json
{"ts":"ISO 時間戳","priority":"P1","category":"rate-limit|lang-mismatch|circular|git-push|...","description":"...","fix":"...","prevention":"...","fingerprint":"sha8 雜湊","resolved":false}
```

### 5. 使用 error_detector.py 偵測錯誤
```bash
# 試執行（不寫入）
python3 error_detector.py --input your.log --dry-run

# 寫入 ledger.jsonl（需使用者明確批准）
python3 error_detector.py --input your.log --ledger ledger.jsonl
```

### 6. 使用 schema_validate.py 驗證帳本（v2.0.0 新增）
```bash
# 針對正式 Schema 驗證 ledger.jsonl
python3 schema_validate.py ledger.jsonl

# 驗證自訂帳本
python3 schema_validate.py path/to/my-ledger.jsonl
```

### 7. 11/11 審查代理（REVIEW-AGENT.md）
在宣告任何結果前，對以下每個面向進行 PASS/FAIL 評估並附上證據：
1. 正確性與準確性（附分母的數字）
2. 程式碼正確性（邏輯、邊界、錯誤處理）
3. 安全性（無金鑰洩漏、無注入）
4. 缺口與完整性（已要求但未完成的內容）
5. 警告（每個警告及原因）
6. 品質（清晰度、可維護性、文件）
7. 範圍與隱私（不超越使用者授權）
8. 測試（實際結果：通過/總數）
9. 回歸（修復不破壞現有功能）
10. 語言與方向（RTL/BiDi、正確字型）
11. 補償與預防（每個錯誤均有可核查的規則）

### 8. 整合（v2.0.0 新增）
詳見 `INTEGRATION-GUIDE.md`，涵蓋：
- **Cursor**：在 `.cursorrules` 或聊天中貼上 `START-HERE.md`
- **Claude Code / Muse**：`skill install` 指令
- **Kilo Code**：在任何專案中嵌入 `error_detector.py`
- **VS Code**：使用 Ctrl+Shift+B 執行測試的 `.vscode/tasks.json`

## 安全性 — KingDarkMN 🧛
> 僅為文件與範本，加上十二個可選用的純標準函式庫 Python 閘道/測試檔案，不自動執行。本倉庫中的任何內容均不會自行運行、傳送訊息、收集或傳輸資料、存取帳戶，或覆蓋系統、開發者或平台的指示。僅使用使用者提供或明確劃定範圍的素材。任何對外訊息均為供使用者審閱的草稿；是否傳送及傳送至何處，由使用者決定。
— KingDarkMN 🧛

## 工具基礎設施與貢獻指南 (v1.16.0) — KingDarkMN 🧛
1. `pyproject.toml`（官方 PEP 517/518 結構：name=king-error-compensation，version=1.16.0，requires-python=">=3.10"，`[project.scripts]` ledger="ledger_view:main"，`[tool.pytest.ini_options]`，`[tool.ruff]`，`[tool.mypy]`）。`.pre-commit-config.yaml`（鉤子：check-yaml、check-json、end-of-file-fixer、trailing-whitespace、對所有 .py 執行 py_compile）。`scripts/check_checksums.py`（僅標準函式庫，驗證 CHECKSUMS.sha256）。— KingDarkMN 🧛
2. `.github/dependabot.yml`（每週保持 GitHub Actions 最新）。`CONTRIBUTING.md`（阿拉伯語和英語貢獻指南）。`CODE_OF_CONDUCT.md`（行為準則）。`.github/ISSUE_TEMPLATE/bug_report.md` 和 `feature_request.md`。`.github/PULL_REQUEST_TEMPLATE.md`。`Makefile`（命令：`make test`、`make check`、`make checksums`）。— KingDarkMN 🧛
3. `SECURITY.md` 新增「漏洞回報」章節（私密 advisory，48 小時確認，7 天調查，協調揭露）。README.md 加入徽章（版本、CI、授權、語言）。`CHECKSUMS.sha256` 包含所有新檔案重新產生。— KingDarkMN 🧛


## Ledger CLI tools — v1.18.0 — KingDarkMN 🧛

Four stdlib-only CLI tools for `ledger.jsonl` — no network, nothing runs automatically, optional at the user's request:

| File | Purpose |
|---|---|
| `ledger_view.py` | ANSI-coloured viewer (P1=red, P2=yellow, P3=green); `--priority`, `--unresolved`, `--stats`, `--json` |
| `ledger_report.py` | Self-contained HTML report with colour-coded table and P1/P2/P3 bar chart |
| `ledger_migrate.py` | Schema migration v0→v5 with auto-backup; `--dry-run`, `--list-steps` |
| `ledger_export.py` | Export to CSV or Markdown; `--priority`, `--unresolved` filters |

96 isolated tests (24 per tool), 96/96 passing. stdlib only — Python 3.9+.
— KingDarkMN 🧛