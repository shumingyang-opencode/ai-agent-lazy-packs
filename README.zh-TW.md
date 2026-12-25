[**English**](README.md) | [**繁體中文**]() | [**简体中文**](README.zh-CN.md)

---

# Agents 懶人包

> 支援 **OpenCode** 與 **Codex**。每個懶人包都包含安裝、更新與移除說明。

---

## 快速開始

**步驟 1：環境建置**
- 安裝 OpenCode：`npm install -g opencode-ai`（需要 Node.js 18+）

**步驟 2：MCP 設定**
- 將懶人包（MD 檔）內容貼給 AI，它會自動編輯你的 MCP 設定
- OpenCode 設定路徑：`~/.config/opencode/opencode.json`

**步驟 3：安裝技能**
- 告訴 AI：「幫我從 `https://github.com/shumingyang-opencode/ai-agent-lazy-packs` 安裝技能」
- 或用 CLI：`npx skills add https://github.com/shumingyang-opencode/ai-agent-lazy-packs --skill <skill-name> -g -y`

> 各懶人包的詳細需求與步驟，見 [SKILL.md](SKILL.md) 與各懶人包的 MD 檔。

## 使用方式

### 方式一：叫 AI 幫你裝（最簡單）

把這行貼給你的 AI agent：

```
這是 Agents 懶人包 repo https://github.com/shumingyang-opencode/ai-agent-lazy-packs
請讀取 repo 內容，列出所有可用的懶人包，問我要裝哪些。
```

AI 會自動：
1. 讀取 repo 的 `SKILL.md`（安裝入口）
2. 列出全部 13 個懶人包
3. 問你要裝哪些（可以選「全部」）
4. 自動安裝你選的項目

### 方式二：一行指令安裝（OpenCode）

```bash
npx skills add https://github.com/shumingyang-opencode/ai-agent-lazy-packs --skill <skill-name> -g -y
```

可用的 skill 名稱：

| Skill 名稱 | 對應懶人包 |
|------------|------------|
| `browser` | 瀏覽器控制（Playwright + open-computer-use） |
| `browseros-neo` | 瀏覽器自動化（BrowserOS neo） |
| `cli-anything` | CLI 工具探索（cli-anything-hub） |
| `gen-pptx` | 簡報產生器（Spec/Repo 轉可編輯 .pptx） |
| `github` | 連接 GitHub（CLI + push） |
| `gitlab-personal` | 連接個人 GitLab（HTTPS+PAT） |
| `graphify` | 知識圖譜（Graphify） |
| `markitdown` | 文件轉換（MarkItDown） |
| `obsidian` | 連接 Obsidian（MCPVault） |
| `python-qc` | Python 程式碼品質 |
| `raster-to-svg` | 圖片轉向量（vtracer） |
| `system-analysis-report` | 系統分析報告（多語言 HTML） |
| `winmerge` | 檔案/資料夾比對（WinMerge） |

安裝後對 OpenCode 說該技能對應的關鍵字即可啟動。

### 方式三：手動下載 MD 檔

1. 下載對應的懶人包（MD 檔）
2. 開啟終端機，在專案目錄執行 `opencode`
3. 把懶人包內容貼給 AI — 它會自動執行

---

## 帳號與服務設定

懶人包系統包含 **中央帳號資訊管理系統**，讓 AI agent 自動讀取你的服務帳號，不需每次重複詢問。

### 功能說明

- 建立一個 `.md` 檔案集中管理 SVN、GitLab、GitHub、JIRA、Confluence、飛書等服務資訊
- 所有 OpenCode 專案在初始化前，會先透過全域 AGENTS.md 規則讀取此檔案
- 資訊不足時才會詢問，問到的資料自動回寫永久留存

### 如何啟用

1. **複製範本**：將 `個人帳號與服務清單.sample.md` 複製為 `個人帳號與服務清單.md`
2. **填寫資訊**：將所有 `<...>` 佔位符改為你的實際帳號資訊
3. **放置位置**：將該檔案放在 **OpenCode 工作根目錄**（建議同時做為 Obsidian vault 根目錄）
4. **設定全域規則**：建立 `~/.config/opencode/AGENTS.md`（內容詳見範本底部說明）

### 懶人包內建支援

部分懶人包已內建「查閱帳號資訊」步驟，可直接利用此檔案跳過詢問：

| 懶人包 | 自動讀取項目 |
|--------|--------------|
| `github` | GitHub 帳號名稱 |
| `gitlab-personal` | GitLab URL、認證方式 |
| `obsidian` | Vault 根目錄路徑 |

### 安全提醒

PAT / Token **不要**寫入此檔案。它們應存放於平台設定中：

- **OpenCode**：`~/.config/opencode/opencode.json` 的 MCP 環境變數

詳見範本中的「操作規範」與「安全規範」。

---

## Agent 設定對照表

| 項目 | OpenCode |
|------|----------|
| 全域設定 | `~/.config/opencode/opencode.json` |
| Skill 機制 | `.agents/skills/` 或 `~/.agents/skills/`（全域） |
| 命令 | `/` 內建命令 |

---

## 最低先備條件

- [ ] **OpenCode 用戶**：Node.js 18+ 已安裝
- [ ] 電腦有網路連線
- [ ] 各懶人包的先備條件，請參閱 [SKILL.md](SKILL.md) 的「Dependency」欄位

---

## 意見回饋

- **Source**: https://github.com/shumingyang-opencode/ai-agent-lazy-packs

---

## 相關專案

- **OpenCode**：[anomalyco/opencode](https://github.com/anomalyco/opencode) — 本懶人包所服務的 AI Coding Agent
