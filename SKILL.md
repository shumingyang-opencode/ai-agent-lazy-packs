---
name: opencode-lazy-packs
description: Agents lazy packs for OpenCode. Install, configure MCP servers and skills.
---

# Agents 懶人包 — AI Agent 自動安裝入口

當使用者給你這個 repo 網址並說要安裝時，請依以下流程執行：

## 步驟二：認識可用懶人包

This repo provides 15 skills for OpenCode/Codex. Install via npx skills add (OpenCode) or  skill import.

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

## 步驟五：安裝後驗證

每安裝完一個，依照該 skill 內的「完成回報格式」回報結果。全部完成後列出總表。

## 補充說明

- All packs are independent; install in any order
- 已安裝的工具（如 Node.js、Git 等）安裝時會自動跳過
- 全部 skill 內容都在 `skills/<名稱>/SKILL.md`，需要詳細步驟時直接讀取

## 帳號資訊管理

本 repo 提供 `個人帳號與服務清單.sample.md` 作為**中央帳號資訊範本**，可存放於 OpenCode 工作根目錄（兼 Obsidian vault），讓所有懶人包自動讀取你的 SVN、GitLab、GitHub、JIRA、Confluence、飛書等帳號資訊，不需重複詢問。

詳見 README.md 的「新功能：個人帳號與服務清單」一節。
