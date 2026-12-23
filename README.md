# Agents Lazy Packs

> Supports **OpenCode** and **Codex**. Each pack includes install, update and removal instructions.

---

## Quick Start

**Step 1: Environment Setup**
- Install OpenCode: `npm install -g opencode-ai` (requires Node.js 18+)

**Step 2: MCP Setup**
- Paste a Lazy Pack (MD file) content to AI, which will auto-edit your MCP config
- OpenCode config path: `~/.config/opencode/opencode.json`

**Step 3: Install Skills**
- Tell AI: "Help me install skills from `https://github.com/shumingyang-opencode/ai-agent-lazy-packs`"
- Or use CLI: `npx skills add https://github.com/shumingyang-opencode/ai-agent-lazy-packs --skill <skill-name> -g -y`

> For detailed pack requirements and steps, see [SKILL.md](SKILL.md) and each pack's MD file.

## How to Use

### Method 1: Let AI Install (Easiest)

Paste this to your AI agent:

```
This is the Agents Lazy Packs repo https://github.com/shumingyang-opencode/ai-agent-lazy-packs
Please read the repo content, list all available packs, and ask me which ones to install.
```

The AI will:
1. Read the repo's `SKILL.md` (entry point)
2. List all 14 packs
3. Ask which ones you want to install (or "all")
4. Automatically install your selection

### Method 2: One-Line CLI Install (OpenCode)

```bash
npx skills add https://github.com/shumingyang-opencode/ai-agent-lazy-packs --skill <skill-name> -g -y
```

Available skill names:

| Skill Name | Corresponding Pack |
|------------|-------------------|
| `browser` | Browser Control (Playwright + open-computer-use) |
| `browseros-neo` | Browser Automation (BrowserOS neo) |
| `cli-anything` | CLI Tool Discovery (cli-anything-hub) |
| `gen-pptx` | Presentation Generator (Spec/Repo to Editable .pptx) |
| `github` | Connect GitHub (CLI + push) |
| `gitlab-personal` | Connect Personal GitLab (HTTPS+PAT) |
| `graphify` | Knowledge Graph (Graphify) |
| `markitdown` | Document Conversion (MarkItDown) |
| `obsidian` | Connect Obsidian (MCPVault) |
| `project-plan-feature` | Feature Planning (10-Step Plan + init_plan.py) |
| `python-qc` | Python Code Quality |
| `raster-to-svg` | Image to Vector (vtracer) |
| `system-analysis-report` | System Analysis Report (Multi-lang HTML) |
| `winmerge` | File/Folder Comparison (WinMerge) |

Once installed, just say the corresponding keyword to OpenCode.

### Method 3: Manual Download (MD Files)

1. Download the corresponding lazy pack (MD file)
2. Open terminal and run `opencode` in your project directory
3. Paste the pack content to the AI — it will execute automatically

---

## Account & Service Configuration

The lazy pack system includes a **Central Account Management System** that lets the AI agent automatically read your service credentials without asking repeatedly.

### Features

- Create a single `.md` file to manage SVN, GitLab, GitHub, JIRA, Confluence, Feishu, etc.
- All OpenCode projects read this file via the global AGENTS.md rule before initialization
- Only asks when information is missing; answers are automatically persisted

### How to Enable

1. **Copy the template**: `個人帳號與服務清單.sample.md` → `個人帳號與服務清單.md`
2. **Fill in the blanks**: Replace all `<...>` placeholders with your actual info
3. **Place the file**: Put it in your **OpenCode workspace root** (recommended to be the same as your Obsidian vault root)
4. **Set global rules**: Create `~/.config/opencode/AGENTS.md` (see template footer for details)

### Built-in Pack Support

Some packs have a built-in "read account info" step that can use this file:

| Pack | Auto-reads |
|------|------------|
| `github` | GitHub username |
| `gitlab-personal` | GitLab URL, auth method |
| `obsidian` | Vault root path |

### Security Notice

PAT / Tokens should **NOT** be written to this file. Store them in your platform config:

- **OpenCode**: `~/.config/opencode/opencode.json` MCP environment variables

See the template's "Operation Rules" and "Security Rules" for details.

---

## Agent Setup Reference

| Item | OpenCode |
|------|----------|
| Global Config | `~/.config/opencode/opencode.json` |
| Skill Mechanism | `.agents/skills/` or `~/.agents/skills/` (global) |
| Commands | `/` built-in commands |

---

## Minimum Prerequisites

- [ ] **OpenCode users**: Node.js 18+ installed
- [ ] Internet connection
- [ ] See each pack's prerequisites in the "Dependency" column of [SKILL.md](SKILL.md)

---

## Feedback

- **Source**: https://github.com/shumingyang-opencode/ai-agent-lazy-packs

---

## Related Projects

- **OpenCode**: [anomalyco/opencode](https://github.com/anomalyco/opencode) — The AI Coding Agent this pack serves