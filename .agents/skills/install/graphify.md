# install/graphify — Graphify 知識圖譜技能

- 類型：本體安裝宣告
- 驅動：由 `install/SKILL.md` 六階段骨架執行（環境檢查 → 工具安裝 → 安裝 → 設定 → 結案確認）
- 技能本體：`skills/graphify/SKILL.md`（純內容，不含安裝步驟）

## 這個懶人包會幫你做什麼？

讓 OpenCode 可以將專案轉為知識圖譜 — 安裝 Graphify（AI coding assistant skill）：

- 安裝 graphifyy 套件（`uv tool install`）
- 註冊全域 OpenCode 技能（`graphify install --platform opencode`）
- 設定專案層級整合（AGENTS.md + OpenCode plugin）
- 設定 opencode.json 權限
- 建立第一個知識圖譜
- 完成後在任何專案輸入 `/graphify .` 就能產出圖譜

---


## 先備條件

- [ ] **Node.js 18+** 已安裝
- [ ] Python 3.10+ 已安裝
- [ ] uv 已安裝

---


## 請 OpenCode 幫我執行以下步驟

### 步驟一：安裝 graphifyy 套件

```bash
uv tool install graphifyy
```

確認版本：
```bash
graphify --version
```

### 步驟二：註冊全域 OpenCode 技能

```bash
graphify install --platform opencode
```

這會建立以下檔案：
- `~/.agents/skills/graphify/SKILL.md`
- `~/.agents/skills/graphify/references/`（含 extraction-spec、query、hooks 等說明文件）

### 步驟三：註冊專案層級整合

在專案目錄下執行：

```bash
graphify install --project --platform opencode
```

這會建立以下檔案：
- `AGENTS.md`（含 graphify 章節，告訴 OpenCode 優先查圖譜）
- `.opencode/plugins/graphify.js`（每次 Bash 前提示用 query 取代 grep）
- `.opencode/opencode.json`（註冊 plugin）

### 步驟四：設定 opencode.json 權限

確認 `~/.config/opencode/opencode.json` 有 `"graphify": "allow"`（graphify 安裝時可能已自動設定，檢查即可）

### 步驟五：驗證安裝

```bash
graphify --help
ls ~/.agents/skills/graphify/SKILL.md
ls .opencode/plugins/graphify.js
```

### 步驟六：建立知識圖譜

在專案目錄執行：

```bash
graphify extract .
```

或直接在 OpenCode 中輸入：
```
/graphify .
```

產出檔案：
```
graphify-out/
├── graph.html       瀏覽器打開即可互動
├── GRAPH_REPORT.md  架構重點摘要
└── graph.json       完整圖譜資料
```

---


## 解除安裝

### 移除 Skill

```bash
rm -rf ~/.agents/skills/graphify/
```

### 移除 Permission

編輯 `~/.config/opencode/opencode.json`，從 `"permission"` 的 `"skill"` 區塊移除 `"graphify": "allow"`。

### 移除 CLI 工具

```bash
uv tool uninstall graphifyy
```

---
