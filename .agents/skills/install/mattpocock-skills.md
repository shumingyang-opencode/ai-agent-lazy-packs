# install/mattpocock-skills — Matt Pocock Skills（github.com/mattpocock/skills）

- 類型：外部安裝宣告
- 驅動：由 `install/SKILL.md` 六階段骨架執行（環境檢查 → 工具安裝 → 安裝 → 設定 → 結案確認）

## 這個懶人包會幫你做什麼？

安裝 [Matt Pocock](https://github.com/mattpocock/skills) 的工程師技能集（82K+ GitHub Stars），包含 50+ 個小巧、可組合的 AI 程式技能：

- **/grill-me** — 需求追問引擎，讓 AI 反過來拷問你的需求
- **/grill-with-docs** — 進階拷問 + 自動維護 CONTEXT.md（領域詞彙表）與 ADR（架構決策紀錄）
- **/tdd** — 強制紅綠重構循環（垂直切片、曳光彈、獨立真相來源）
- **/diagnose** — 結構化除錯循環：復現 → 最小化 → 假設 → 插樁 → 修復 → 回歸測試
- **/code-review** — 雙代理平行審查：標準軸 + 規格軸，分開報告不交叉
- **/improve-codebase-architecture** — 掃描程式碼架構深化機會
- **/caveman** — 通訊壓縮模式，省 75% Token
- 更多：/prototype, /zoom-out, /to-prd, /to-issues, /handoff, /write-a-skill 等

> 本懶人包會將所有技能安裝為**全域技能**（`~/.agents/skills/`），所有專案都可使用。

---

## 先備條件

- [ ] **Node.js 18+** 已安裝
- [ ] 電腦有網路連線

---

## 自動安裝步驟

> 把這份檔案的內容貼給 OpenCode，它會自動執行。

---

### 步驟一：安裝 Matt Pocock Skills

```bash
# 安裝所有技能到全域 ~/.agents/skills/（-g 全域，-y 跳過確認）
npx skills add mattpocock/skills -g -y
```

### 步驟二：初始化設定

在專案目錄中執行以下指令，讓 AI 幫你執行初始化：

```bash
# 在專案根目錄啟動 AI 對話，然後輸入：
/setup-matt-pocock-skills
```

初始化會詢問：
- 使用的 Issue Tracker（GitHub Issues / JIRA / Linear / 無）
- Triage 標籤名稱
- 文件路徑

### 步驟三：驗證安裝

```bash
# 列出已安裝的全域技能
npx skills list -g
```

應看到 `grill-me`、`tdd`、`diagnose`、`code-review` 等技能。

---

## 使用方式範例

安裝後，直接在 AI 對話中輸入斜線指令即可啟動對應技能：

| 情境 | 指令 | 說明 |
|------|------|------|
| 需求不明確 | `/grill-me` | AI 反過來追問你需求細節，一次一個問題 |
| 開始新功能 | `/grill-with-docs` | 拷問 + 自動建立 CONTEXT.md 和 ADR |
| 寫新功能 | `/tdd` | 強制先寫測試再實作，紅綠重構循環 |
| 除錯 | `/diagnose` | 結構化除錯流程 |
| 審查程式碼 | `/code-review` | 雙代理平行審查 |
| 檢查架構 | `/improve-codebase-architecture` | 掃描架構深化機會 |
| 壓縮溝通 | `/caveman` | 極簡輸出，省 Token |
| 交接工作 | `/handoff` | 壓縮目前對話為交接文件 |

---

## 常見問題

| 問題 | 解答 |
|------|------|
| 安裝後技能沒出現？ | 重啟 AI 對話，或執行 `/reload-skills` |
| 只想裝部分技能？ | 用 `npx skills add mattpocock/skills -g --list` 先列出，再用 `--skill` 指定 |
| 如何更新？ | 執行 `npx skills update` |
| 如何移除特定技能？ | `npx skills remove <技能名>` |
| 這是 Claude Code 專用的嗎？ | 原始設計給 Claude Code，但 SKILL.md 格式已成為開放標準，OpenCode / Trae 均可使用 |

---

## 完成回報格式

- 安裝完成狀態：成功 / 失敗
- 全域技能列表數量
- 選擇一個技能測試（如 `/grill-me`）

---

## 更新紀錄

| 日期 | 版本 | 更新內容 |
|------|------|---------|
| 2026-08-19 | v0.1 | 初版 |
| 2026-10-07 | v0.2 | 更新到上游 1.3.1：新增 `implement-spec / pr / retro`，刪除 `resolving-merge-conflicts`，`CONTEXT.md` → `GLOSSARY.md` Breaking（舊專案需 `git mv`，已遷移 trae-lark-integration-eval / jetson-thor-sensor-isp / mattpocock-skills-tw）；`handoff` 重貼 Obsidian Vault 客製；新增公司 JIRA / Trac tracker 模板（見 `~/.agents/skills/setup-matt-pocock-skills/issue-tracker-jira.md`、`issue-tracker-trac.md`） |
