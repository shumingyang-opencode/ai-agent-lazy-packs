# AGENTS.md — opencode-lazy-packs

## 專案概述

OpenCode / Codex AI Agent 懶人包倉庫。提供技能本體（`skills/`）+ 安裝中樞宣告（`.agents/skills/install/`）+ 帳號清單範本，讓使用者一鍵安裝 MCP、Skills 與工作流技能。

## 資料夾結構

```
opencode-lazy-packs/
├── SKILL.md                    # 頂層 entry point（OpenCode skill 格式）
├── README.md                   # 人類可讀說明（三語）
├── AGENTS.md                   # AI agent 專案規則
├── TEMPLATE_VARIABLES.md       # 模板變數定義
├── 個人帳號與服務清單.sample.md  # 帳號清單範本（脫敏版）
├── skills/                     # 14 個技能本體（純名稱，無編號）
├── .agents/skills/install/     # 15 個 install 宣告檔
├── .archify/                   # 互動式架構圖
└── scripts/                    # 專案級腳本
```

## 技術棧

- Markdown（技能定義）
- Python（部分 skill 的 scripts）
- PowerShell（部分 skill 的 scripts）
- Node.js（gen-pptx, system-analysis-report）

## 核心規則

1. **技能目錄命名**：目錄名稱 = skill name = frontmatter name，三者必須一致
2. **Scripts 統一**：所有可執行腳本放在 `scripts/` 子目錄
3. **變數化**：個人化路徑使用 `TEMPLATE_VARIABLES.md` 的 `{{...}}` 變數
4. **公開 repo**：不包含公司/個人專用資訊，所有帳號/路徑使用佔位符

## 安裝方式

- **OpenCode**：`npx skills add https://github.com/shumingyang-opencode/opencode-lazy-packs --skill <skill-name> -g -y`
- **Codex**：手動複製 skill 目錄到 `~/.codex/skills/`

## MCP 設定

MCP servers 設定在 `~/.config/opencode/opencode.json` 的 `"mcp"` 區塊。

## Obsidian Vault 聯動

- Vault 路徑：`{{OBSIDIAN_VAULT_PATH}}`（由使用者在安裝時設定）
- 個人帳號清單：`個人帳號與服務清單.md`（本地，不入 repo）

## 安全規範

- PAT / Token 僅存放於 `opencode.json` 的 MCP 環境變數中
- 不得將 PAT 原文寫入任何檔案
- `個人帳號與服務清單.sample.md` 僅使用佔位符 `<...>`