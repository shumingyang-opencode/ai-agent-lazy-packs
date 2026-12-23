---
name: opencode-lazy-packs
description: Agents 懶人包全集 — 環境建置、MCP 串接、技能安裝，支援 OpenCode、Trae IDE、Codex 等多平台。說「安裝懶人包」「agents 懶人包」「trae 安裝」時載入
---

# Agents 懶人包 — AI Agent 自動安裝入口

當使用者給你這個 repo 網址並說要安裝時，請依以下流程執行：

## 步驟一：確認使用者平台

先問使用者用的是哪個平台：

```
你使用的是 OpenCode 還是 Trae IDE？
```

- **OpenCode** → 使用 `npx skills add` 一鍵安裝
- **Trae IDE** → 依照每個懶人包末尾的「Trae 對應操作」區塊手動設定

## 步驟二：認識可用懶人包

This repo provides 15 skills for OpenCode/Trae IDE/Codex. Install via npx skills add (OpenCode) or Trae skill import.

| Skill name | Description | Dependency |
|----------|------|------|
| browser | Setup Playwright + open-computer-use | None |
| browseros-neo | Browser automation | None |
| cli-anything | CLI tool discovery | None |
| gen-pptx | Engineering PPT generation | None |
| github | Setup GitHub CLI + push | None |
| gitlab-personal | Setup personal GitLab (HTTPS+PAT) | GitLab account |
| graphify | Setup Graphify knowledge graph | uv |
| markitdown | Setup MarkItDown document conversion | None |
| obsidian | Setup Obsidian MCPVault | Obsidian vault |
| project-plan-feature | Feature planning | codebase-memory-mcp |
| python-qc | Python code quality | Python 3 |
| raster-to-svg | Image to vector | vtracer |
| system-analysis-report | System analysis report | Node 18+ |
| winmerge | File/folder comparison | WinMerge |
| workflow-skills | Setup startup/shutdown/project-init | Obsidian |

## 步驟三：讓使用者選擇

列出上表給使用者看，然後問：

```
以上是這份懶人包的所有項目。

你可以：
- For example, enter browser github obsidian to install these three
- 若有已安裝的項目 → 告訴我跳過

你要安裝哪些？
```

## 步驟四：依序安裝（依平台執行對應步驟）

### OpenCode 用戶

對使用者選取的每個 skill，執行：

```bash
npx skills add https://github.com/shumingyang-opencode/opencode-lazy-packs --skill <skill名稱> -g -y
```

### Trae 用戶

對使用者選取的每個項目，讀取對應的 `.md` 檔末尾的「Trae 對應操作」區塊，依照該區塊的步驟執行。若該區塊說明 CLI 工具安裝方式與 OpenCode 相同，則直接執行對應的 CLI 指令。

> If a .md file lacks a Trae section (e.g. graphify, system-analysis-report), manual setup is required.

### Trae 安裝層級詢問（安裝前）

Trae 用戶在安裝每個技能/MCP 前，必須先詢問：

```
這個服務要安裝到哪裡？
- 全域（推薦，所有專案可用）
- 專案（僅當前專案）
```

依選擇決定路徑：

| 類型 | 全域路徑 | 專案路徑 |
|------|---------|---------|
| MCP | `%APPDATA%\Trae\User\mcp.json` 的 `"mcpServers"` | `.trae/mcp.json` 的 `"mcpServers"` |
| Skill | `~/.agents/skills/<技能目錄>/` | `.agents/skills/<技能目錄>/` |

> 各懶人包的「Trae 對應操作」區塊已內建此詢問與對應路徑。

## 步驟五：安裝後驗證

每安裝完一個，依照該 skill 內的「完成回報格式」回報結果。全部完成後列出總表。

### 平台設定路徑速查

| | OpenCode | Trae IDE |
|---|---|---|
| 專案 MCP | `opencode.json` 的 `"mcp"` | `.trae/mcp.json` 的 `"mcpServers"` |
| 全域 MCP | `~/.config/opencode/opencode.json` 的 `"mcp"` | `%APPDATA%\Trae\User\mcp.json` 的 `"mcpServers"` |
| 專案 Skills | `.agents/skills/` | `.agents/skills/` |
| 全域 Skills | `~/.agents/skills/` | `~/.agents/skills/` |
| 專案規則 | `AGENTS.md` | `AGENTS.md` / `.trae/rules/` |

## 補充說明

- env-setup: All packs depend on this; recommended to install first
- 已安裝的工具（如 Node.js、Git 等）安裝時會自動跳過
- 全部 skill 內容都在 `skills/<名稱>/SKILL.md`，需要詳細步驟時直接讀取

## 帳號資訊管理

本 repo 提供 `個人帳號與服務清單.sample.md` 作為**中央帳號資訊範本**，可存放於 OpenCode 工作根目錄（兼 Obsidian vault），讓所有懶人包自動讀取你的 SVN、GitLab、GitHub、JIRA、Confluence、飛書等帳號資訊，不需重複詢問。

詳見 README.md 的「新功能：個人帳號與服務清單」一節。
