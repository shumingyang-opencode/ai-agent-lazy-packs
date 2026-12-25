[**English**](README.md) | [**繁体中文**](README.zh-TW.md) | [**简体中文**]()

---

# Agents 懒人包

> 支持 **OpenCode** 与 **Codex**。每个懒人包都包含安装、更新与移除说明。

---

## 快速开始

**步骤 1：环境搭建**
- 安装 OpenCode：`npm install -g opencode-ai`（需要 Node.js 18+）

**步骤 2：MCP 设置**
- 将懒人包（MD 文件）内容粘贴给 AI，它会自动编辑你的 MCP 配置
- OpenCode 配置路径：`~/.config/opencode/opencode.json`

**步骤 3：安装技能**
- 告诉 AI：「帮我从 `https://github.com/shumingyang-opencode/ai-agent-lazy-packs` 安装技能」
- 或用 CLI：`npx skills add https://github.com/shumingyang-opencode/ai-agent-lazy-packs --skill <skill-name> -g -y`

> 各懒人包的详细需求与步骤，见 [SKILL.md](SKILL.md) 与各懒人包的 MD 文件。

## 使用方式

### 方式一：叫 AI 帮你装（最简单）

把这行粘贴给你的 AI agent：

```
这是 Agents 懒人包 repo https://github.com/shumingyang-opencode/ai-agent-lazy-packs
请读取 repo 内容，列出所有可用的懒人包，问我要装哪些。
```

AI 会自动：
1. 读取 repo 的 `SKILL.md`（安装入口）
2. 列出全部 13 个懒人包
3. 问你要装哪些（可以选「全部」）
4. 自动安装你选的项目

### 方式二：一行指令安装（OpenCode）

```bash
npx skills add https://github.com/shumingyang-opencode/ai-agent-lazy-packs --skill <skill-name> -g -y
```

可用的 skill 名称：

| Skill 名称 | 对应懒人包 |
|------------|------------|
| `browser` | 浏览器控制（Playwright + open-computer-use） |
| `browseros-neo` | 浏览器自动化（BrowserOS neo） |
| `cli-anything` | CLI 工具探索（cli-anything-hub） |
| `gen-pptx` | 简报生成器（Spec/Repo 转可编辑 .pptx） |
| `github` | 连接 GitHub（CLI + push） |
| `gitlab-personal` | 连接个人 GitLab（HTTPS+PAT） |
| `graphify` | 知识图谱（Graphify） |
| `markitdown` | 文档转换（MarkItDown） |
| `obsidian` | 连接 Obsidian（MCPVault） |
| `python-qc` | Python 代码质量 |
| `raster-to-svg` | 图片转矢量（vtracer） |
| `system-analysis-report` | 系统分析报告（多语言 HTML） |
| `winmerge` | 文件/文件夹对比（WinMerge） |

安装后对 OpenCode 说该技能对应的关键字即可启动。

### 方式三：手动下载 MD 文件

1. 下载对应的懒人包（MD 文件）
2. 打开终端，在项目目录执行 `opencode`
3. 把懒人包内容粘贴给 AI — 它会自动执行

---

## 账号与服务配置

懒人包系统包含 **中央账号信息管理系统**，让 AI agent 自动读取你的服务账号，不需每次重复询问。

### 功能说明

- 建立一个 `.md` 文件集中管理 SVN、GitLab、GitHub、JIRA、Confluence、飞书等服务信息
- 所有 OpenCode 项目在初始化前，会先通过全局 AGENTS.md 规则读取此文件
- 信息不足时才会询问，问到的资料自动回写永久留存

### 如何启用

1. **复制模板**：将 `個人帳號與服務清單.sample.md` 复制为 `個人帳號與服務清單.md`
2. **填写信息**：将所有 `<...>` 占位符改为你的实际账号信息
3. **放置位置**：将该文件放在 **OpenCode 工作根目录**（建议同时做为 Obsidian vault 根目录）
4. **设置全局规则**：建立 `~/.config/opencode/AGENTS.md`（内容详见模板底部说明）

### 懒人包内置支持

部分懒人包已内置「查阅账号信息」步骤，可直接利用此文件跳过询问：

| 懒人包 | 自动读取项目 |
|--------|--------------|
| `github` | GitHub 账号名称 |
| `gitlab-personal` | GitLab URL、认证方式 |
| `obsidian` | Vault 根目录路径 |

### 安全提醒

PAT / Token **不要**写入此文件。它们应存放于平台配置中：

- **OpenCode**：`~/.config/opencode/opencode.json` 的 MCP 环境变量

详见模板中的「操作规范」与「安全规范」。

---

## Agent 配置对照表

| 项目 | OpenCode |
|------|----------|
| 全局配置 | `~/.config/opencode/opencode.json` |
| Skill 机制 | `.agents/skills/` 或 `~/.agents/skills/`（全局） |
| 命令 | `/` 内置命令 |

---

## 最低先决条件

- [ ] **OpenCode 用户**：Node.js 18+ 已安装
- [ ] 电脑有网络连接
- [ ] 各懒人包的先决条件，请参阅 [SKILL.md](SKILL.md) 的「Dependency」栏位

---

## 意见反馈

- **Source**: https://github.com/shumingyang-opencode/ai-agent-lazy-packs

---

## 相关项目

- **OpenCode**：[anomalyco/opencode](https://github.com/anomalyco/opencode) — 本懒人包所服务的 AI Coding Agent
