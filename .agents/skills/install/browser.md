# install/browser — Playwright MCP + open-computer-use

- 類型：配置宣告
- 驅動：由 `install/SKILL.md` 六階段骨架執行（環境檢查 → 工具安裝 → 安裝 → 設定 → 結案確認）

## 這個懶人包會幫你做什麼？

讓 OpenCode 可以控制瀏覽器和桌面應用：
- 安裝 Playwright MCP（網頁控制）
- 安裝 open-computer-use（桌面自動化）
- 寫入 opencode.json 設定
- 驗證連線

---

## 先備條件

- [ ] **Node.js 18+** 已安裝
- [ ] 電腦有網路

---

## 請 OpenCode 幫我執行以下步驟

### 步驟一：寫入 Playwright MCP 設定

編輯 `~/.config/opencode/opencode.json`，加入：

```json
{
  "mcp": {
    "playwright": {
      "type": "local",
      "command": ["npx", "-y", "@playwright/mcp"],
      "enabled": true
    }
  }
}
```

### 步驟二：安裝 open-computer-use

```bash
npm install -g open-computer-use
```

確認指令可用：
```bash
open-computer-use --version
```

### 步驟三：寫入 open-computer-use MCP 設定

**Windows：**
> ⚠️ `npx open-computer-use install-opencode-mcp` 會提示 `requires a POSIX shell`，請手動編輯設定檔。

編輯 `~/.config/opencode/opencode.json`，加入：

**macOS / Linux：**
```bash
npx open-computer-use install-opencode-mcp
```
此指令會自動加入設定，完成後跳至步驟四驗證。

手動編輯（兩種平台皆適用）：
`~/.config/opencode/opencode.json` 加入：

```json
{
  "mcp": {
    "open-computer-use": {
      "type": "local",
      "command": ["open-computer-use", "mcp"],
      "enabled": true
    }
  }
}
```

> 💡 **為什麼不用 npx？** open-computer-use 的 MCP server 需要用 `open-computer-use mcp` 子命令啟動。用 `npx -y open-computer-use` 不會正確暴露 MCP 工具。

---

### 步驟四：驗證 Playwright

重新開啟 OpenCode，然後問它：

```
請開啟 https://example.com 並告訴我頁面標題是什麼。
```

### 步驟五：驗證 open-computer-use

```
請截圖我的桌面（或特定視窗）。
```

---

## 完成回報格式

```md
## 瀏覽器控制安裝完成

- Playwright MCP：已設定 / 已啟用
- open-computer-use：已設定 / 已啟用
- 瀏覽器導航測試：成功 / 失敗
- 桌面截圖測試：成功 / 失敗
```

---

## 常見問題

| 問題 | 解法 |
|------|------|
| Playwright 首次執行下載瀏覽器很慢 | 等待下載完成，只需一次 |
| open-computer-use 找不到視窗 | 確認目標應用正在執行 |
| `npx open-computer-use` 工具不出現 | 改用 `command: ["open-computer-use", "mcp"]` |
| `install-opencode-mcp` 報錯 | Windows 限定：手動編輯 opencode.json，不執行自動安裝。macOS/Linux 無此問題 |

---

## 解除安裝

### 移除 MCP 設定

編輯 `~/.config/opencode/opencode.json`，從 `"mcp"` 區塊移除 `playwright` 與 `open-computer-use` 段落。

### 移除 CLI 工具

```bash
npm uninstall -g open-computer-use
```

---

## Trae 對應操作

> 若你使用 **Trae IDE**，以下為對應的安裝/更新/移除步驟。

### 在 Trae 上安裝（專案層級）

編輯 `.trae/mcp.json`（若無則建立），在 `"mcpServers"` 區塊加入：

```json
{
  "mcpServers": {
    "playwright": {
      "command": "npx",
      "args": ["-y", "@playwright/mcp"]
    },
    "open-computer-use": {
      "command": "open-computer-use",
      "args": ["mcp"]
    }
  }
}
```

### 在 Trae 上安裝（全域）

編輯 `%APPDATA%\Trae\User\mcp.json`，在 `"mcpServers"` 區塊加入相同設定。

### 在 Trae 上更新

重複安裝步驟，覆蓋原有設定即可。

### 在 Trae 上移除

- **專案**：從 `.trae/mcp.json` 的 `"mcpServers"` 移除對應區塊
- **全域**：從 `%APPDATA%\Trae\User\mcp.json` 的 `"mcpServers"` 移除對應區塊

> CLI 工具的安裝/更新/移除方式與 OpenCode 相同，無需額外步驟。

---

## 更新紀錄

| 日期 | 版本 | 更新內容 |
|------|------|---------|
| 2026-05-25 | v0.3 | 初始版本 |
| 2026-05-19 | v0.2 | 修正 open-computer-use 啟動方式 |
| 2026-05-19 | v0.1 | 初版 |
