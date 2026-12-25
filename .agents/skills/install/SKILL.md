---
name: install
description: Central install hub for OpenCode lazy packs. Provides installation instructions for all available skills.
---

# Install Hub

This is the central installation hub for the ai-agent-lazy-packs repository.

## Available Skills

| Skill | Description | Install Declaration |
|-------|-------------|-------------------|
| `browser` | Browser MCP setup | `browser.md` |
| `browseros-neo` | Browser automation | `browseros-neo.md` |
| `cli-anything` | CLI tool discovery | `cli-anything.md` |
| `gen-pptx` | PPT generation | `gen-pptx.md` |
| `github` | GitHub CLI setup | `github.md` |
| `gitlab-personal` | Setup personal GitLab (HTTPS+PAT) | `gitlab-personal.md` |
| `graphify` | Knowledge graph | `graphify.md` |
| `markitdown` | Document conversion | `markitdown.md` |
| `mattpocock-skills` | Matt Pocock skills | `mattpocock-skills.md` |
| `obsidian` | Obsidian MCP setup | `obsidian.md` |
| `python-qc` | Python code quality | `python-qc.md` |
| `raster-to-svg` | Image to vector | `raster-to-svg.md` |
| `system-analysis-report` | System analysis report | `system-analysis-report.md` |
| `winmerge` | File/folder comparison | `winmerge.md` |

## Installation

### Method 1: Let AI Install (Easiest)

Paste this to your AI agent:

```
This is the Agents Lazy Packs repo https://github.com/shumingyang-opencode/ai-agent-lazy-packs
Please read the repo content, list all available packs, and ask me which ones to install.
```

### Method 2: CLI Install (OpenCode)

```bash
npx skills add https://github.com/shumingyang-opencode/ai-agent-lazy-packs --skill <skill-name> -g -y
```

## Template Variables

See `TEMPLATE_VARIABLES.md` for variable definitions used during installation.