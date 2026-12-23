---
name: obsidian
description: 連接 Obsidian，讓 OpenCode 讀寫第二大腦筆記。說「連接 Obsidian」「設定 Obsidian vault」時載入。
---

# 連接 Obsidian

透過 `@bitbonsai/mcpvault` 讓 OpenCode 讀寫 Obsidian vault。

## 步驟

### 1. 找到 Obsidian vault 路徑
搜尋含 `.obsidian` 子資料夾的目錄：
```powershell
Get-ChildItem -Path '{{OBSIDIAN_VAULT_PATH}}' -Recurse -Directory |
  Where-Object { Test-Path (Join-Path $_.FullName ".obsidian") }
```
確認使用者這是主要 vault。

### 2. 安裝 mcpvault
```bash
npm install -g @bitbonsai/mcpvault
```

### 3. 寫入 opencode.json
```json
"obsidian": {
  "type": "local",
  "command": ["npx", "@bitbonsai/mcpvault", "{{OBSIDIAN_VAULT_PATH}}"],
  "enabled": true
}
```

### 4. 驗證
重啟 OpenCode 後：「列出 Obsidian vault 根目錄」→ 再建立測試筆記。

### 5. 安裝 kepano/obsidian-skills
由 Obsidian 創辦人開發，提供 5 個進階技能：
```bash
git clone https://github.com/kepano/obsidian-skills.git ~/.agents/skills/obsidian-skills
```
重啟 OpenCode 後確認 5 個技能已載入。

### 進階：CLI-Anything Obsidian CLI
若需全文檢索、metadata 操作等進階功能：
1. 在 Obsidian 安裝 Local REST API plugin
2. `pip install cli-anything-hub && cli-hub install obsidian`

回報格式：vault 路徑、mcpvault 版本、讀取/寫入測試結果、obsidian-skills 5 項。 
