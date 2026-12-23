# install/obsidian — Obsidian vault + mcpvault MCP

- 類型：配置宣告
- 驅動：由 `install/SKILL.md` 六階段骨架執行（環境檢查 → 工具安裝 → 安裝 → 設定 → 結案確認）

## 這個懶人包會幫你做什麼？

讓 OpenCode 可以讀寫你的 Obsidian 筆記本：
- 找到 Obsidian vault 位置
- 安裝 MCPVault（@bitbonsai/mcpvault）
- 寫入 opencode.json MCP 設定
- 驗證讀寫

---

## 先備條件

- [ ] Node.js 18+ 已安裝
- [ ] Obsidian 應用程式已安裝（未安裝見下方「應用程式取得」流程）
- [ ] 已有 Obsidian vault（或依步驟一建立）

### Obsidian 應用程式取得（未安裝時）

- 檢查方式：Windows `winget list Obsidian.Obsidian`；macOS `/Applications/Obsidian.app` 是否存在。
- 未安裝 → 以 question 詢問使用者是否要自動安裝：
  - **同意** → Windows：`winget install -e --id Obsidian.Obsidian`；macOS：`brew install --cask obsidian`。安裝完成後繼續本宣告流程。
  - **不同意** → 提示「請手動至 [obsidian.md](https://obsidian.md) 下載安裝完畢後，再重新運行懶人包安裝」，並中止本宣告（不執行後續步驟）。

---

## 請 OpenCode 幫我執行以下步驟

### 步驟一：設定 Obsidian vault 根目錄

**建議將 vault 設為 OpenCode 工作根目錄**（例如 `D:\workspace\OpenCode\`），原因：
- OpenCode 的所有專案檔案同時也是 Obsidian 筆記，兩者統一管理
- OpenCode global rules (AGENTS.md) will read vault config from personal account list if available.

- 不需維護兩套檔案路徑

若尚未有 vault：

```bash
# 在 OpenCode 根目錄建立 .obsidian 資料夾
mkdir <OpenCode_ROOT_DIR>/.obsidian
# 用 Obsidian 應用程式 → 開啟資料夾作為 vault
```

若已有 vault，有三種選擇：

| 選項 | 做法 | 適合時機 |
|------|------|---------|
| **A（推薦）** | 將既有 vault 搬到 OpenCode 根目錄 | 希望統一管理 |
| **B** | 直接指向既有 vault，不變動 | 既有 vault 內容龐大不想搬 |
| **C** | 用 OpenCode 根目錄開新 vault，保留舊 vault | 想分開管理 |

確認條件：
- 資料夾存在
- 裡面有 `.obsidian` 子資料夾（或準備建立）
- 使用者確認 vault 路徑

> Vault path (configure during install): ask user for Obsidian vault path.


---

### 步驟二：安裝 mcpvault

```bash
npm install -g @bitbonsai/mcpvault
```

確認安裝位置：

**Windows：**
```bash
where.exe mcpvault
```

**macOS / Linux：**
```bash
which mcpvault
```

---

### 步驟三：寫入 OpenCode MCP 設定

編輯 `~/.config/opencode/opencode.json`，加入：

```json
{
  "mcp": {
    "obsidian": {
      "type": "local",
      "command": ["npx", "@bitbonsai/mcpvault", "<VAULT_PATH>"],
      "enabled": true
    }
  }
}
```

**Windows 範例：**
```json
{
  "mcp": {
    "obsidian": {
      "type": "local",
      "command": ["npx", "@bitbonsai/mcpvault", "C:\\Users\\<USERNAME>\\Documents\\Secondbrain"],
      "enabled": true
    }
  }
}
```

**macOS 範例：**
```json
{
  "mcp": {
    "obsidian": {
      "type": "local",
      "command": ["npx", "@bitbonsai/mcpvault", "/Users/<USERNAME>/Documents/Secondbrain"],
      "enabled": true
    }
  }
}
```

---

### 步驟四：驗證連線

重新開啟 OpenCode，然後問它：

```
請列出我的 Obsidian vault 根目錄的資料夾。
```

再測試寫入：

```
請在我的 Obsidian 建立一則測試筆記，內容寫「OpenCode 已成功連接 Obsidian」。
```

---

### 步驟五：自動安裝 Obsidian 技能套件（kepano/obsidian-skills）

此套件由 Obsidian 創辦人 [kepano](https://github.com/kepano) 開發，提供 5 個強化 Obsidian 操作能力的技能（**39K stars**）：

| 技能 | 用途 |
|------|------|
| `obsidian-markdown` | 建立和編輯 Obsidian 格式 Markdown（wikilinks、callouts、properties） |
| `obsidian-bases` | 建立和編輯 Obsidian Bases（`.base` 檔案 — 資料庫檢視、篩選、公式） |
| `json-canvas` | 建立和編輯 JSON Canvas（`.canvas` 檔案 — 節點、連線、心智圖） |
| `obsidian-cli` | 透過 Obsidian CLI 讀寫筆記、管理插件與佈景主題 |
| `defuddle` | 從網頁提取純淨 Markdown，去除導覽雜訊節省 Token |

安裝方式：

```bash
# 複製到 OpenCode 技能目錄
git clone https://github.com/kepano/obsidian-skills.git ~/.agents/skills/obsidian-skills
```

OpenCode 會自動掃描 `~/.agents/skills/` 下的所有 SKILL.md，不需額外設定。Trae IDE 共用同一全域技能目錄，套件裝好後兩平台皆可用。

驗證安裝：

重啟 OpenCode 後問它：

```
你有哪些 Obsidian 相關的技能可以用？
```

預期看到 5 個技能：`obsidian-markdown`、`obsidian-bases`、`json-canvas`、`obsidian-cli`、`defuddle`。

> 💡 mcpvault（步驟二）提供基本的 vault 讀寫能力；kepano/obsidian-skills 則提供格式編輯、CLI 操作、網頁內容擷取等進階功能。兩者相輔相成。

### 步驟六：安裝 Obsidian 外掛套件（6 個，自動）

自動安裝 6 個社群外掛至 vault `.obsidian/plugins/`，並合併寫入 `community-plugins.json` 啟用清單（不覆寫既有清單）：

| 外掛 id | 官方 repo | 用途 |
|---------|----------|------|
| `dataview` | `blacksmithgu/obsidian-dataview` | 資料查詢（工作流 session 彙整依賴） |
| `obsidian-git` | `Vinzent03/obsidian-git` | Vault Git 同步（shutdown 流程依賴） |
| `code-editor` | `saltyfireball/obsidian-code-editor` | 程式碼編輯 |
| `data-editor` | `briansunter/obsidian-data-editor` | 結構化資料編輯 |
| `table-csv` | `crossbeat461-a11y/table-csv` | CSV 表格編輯 |
| `vault-svn` | `caesarloo/obsidian-svn` | Vault SVN 同步（SVN 專案用） |

安裝方式（各外掛相同）：下載該 repo 最新 release 的 `main.js` / `manifest.json` / `styles.css`（若有）至 `<vault>/.obsidian/plugins/<id>/`，再將 `<id>` 加入 `<vault>/.obsidian/community-plugins.json` 陣列。

驗證：重啟 Obsidian → 設定 → 社群外掛清單應見 6 個且已啟用。

---

## 完成回報格式

```md
## Obsidian 連接完成

- Vault 路徑：<VAULT_PATH>
- mcpvault：已安裝 / 未安裝
- MCP 設定：已寫入 opencode.json
- 讀取測試：成功 / 失敗
- 寫入測試：成功 / 失敗
- kepano/obsidian-skills：已安裝（5 項技能）
- 外掛套件：6 個（dataview / obsidian-git / code-editor / data-editor / table-csv / vault-svn）已安裝並啟用

---

## 已安裝的 Obsidian 技能說明

安裝來源：kepano/obsidian-skills（39K stars，Obsidian 創辦人開發）
遵循 [Agent Skills 規格](https://agentskills.io/specification)，相容所有支援 SKILL.md 的 AI agent。

| 技能 | 說明 |
|------|------|
| `obsidian-markdown` | 建立和編輯 Obsidian Flavored Markdown（`.md`）— wikilinks、embeds、callouts、properties 等 Obsidian 特有語法 |
| `obsidian-bases` | 建立和編輯 Obsidian Bases（`.base`）— 資料庫檢視、篩選、公式、摘要 |
| `json-canvas` | 建立和編輯 JSON Canvas（`.canvas`）— 節點、連線、群組、心智圖 |
| `obsidian-cli` | 透過 Obsidian CLI 操作 vault — 讀寫筆記、管理插件與佈景主題開發 |
| `defuddle` | 從網頁提取純淨 Markdown — 去除導覽雜訊節省 Token，取代 WebFetch |
```

---

## 常見問題

| 問題 | 平台 | 解法 |
|------|------|------|
| `npm install -g` 出現 EPERM | Windows | 以系統管理員身分執行 |
| `npm install -g` 出現 EACCES | macOS | 使用 `sudo npm install -g` 或設定 npm prefix |
| 找不到 vault | 通用 | 搜尋 `.obsidian` 資料夾位置（見步驟一） |
| opencode.json 格式錯誤 | 通用 | JSON 最後一項不能有逗號，路徑需加雙引號 |

---

## 解除安裝

### 移除 MCP 設定

編輯 `~/.config/opencode/opencode.json`，從 `"mcp"` 區塊移除 `obsidian` 段落。

### 移除 CLI 工具

```bash
npm uninstall -g @bitbonsai/mcpvault
```

---

## Trae 對應操作

> 若你使用 **Trae IDE**，以下為對應的安裝/更新/移除步驟。

### 在 Trae 上安裝（專案層級）

編輯 `.trae/mcp.json`（若無則建立），在 `"mcpServers"` 區塊加入：

```json
{
  "mcpServers": {
    "obsidian": {
      "command": "npx",
      "args": ["@bitbonsai/mcpvault", "<VAULT_PATH>"]
    }
  }
}
```

### 在 Trae 上安裝（全域）

編輯 `%APPDATA%\Trae\User\mcp.json`，在 `"mcpServers"` 區塊加入相同設定。

### 在 Trae 上更新

重複安裝步驟，覆蓋原有設定即可。

### 在 Trae 上移除

- **專案**：從 `.trae/mcp.json` 的 `"mcpServers"` 移除 `obsidian` 區塊
- **全域**：從 `%APPDATA%\Trae\User\mcp.json` 的 `"mcpServers"` 移除 `obsidian` 區塊

> CLI 工具的安裝/更新/移除方式與 OpenCode 相同，無需額外步驟。

---

## 更新紀錄

| 日期 | 版本 | 更新內容 |
|------|------|---------|
| 2026-06-18 | v0.3 | 拆分 Windows/macOS 章節，加入 macOS 專屬路徑與搜尋指令 |
| 2026-05-25 | v0.2 | 初始版本 |
| 2026-05-19 | v0.1 | 初版 |
