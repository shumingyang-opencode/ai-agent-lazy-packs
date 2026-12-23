# install/markitdown — MarkItDown 文件轉換技能

- 類型：本體安裝宣告
- 驅動：由 `install/SKILL.md` 六階段骨架執行（環境檢查 → 工具安裝 → 安裝 → 設定 → 結案確認）
- 技能本體：`skills/markitdown/SKILL.md`（純內容，不含安裝步驟）

## 這個懶人包會幫你做什麼？

讓 OpenCode 可以自動將非 Markdown 文件（PDF、Word、Excel、PowerPoint、HTML、CSV、JSON、XML、圖片等）轉換為 Markdown 格式：

- 安裝 MarkItDown（Microsoft 官方文件轉換工具，含音訊轉錄支援）
- 安裝 ffmpeg（音訊解碼所需）
- 安裝 markitdown skill（SKILL.md + convert.py）
- 設定 opencode.json 權限
- 測試文件轉換
- 完成後遇到檔案自動先轉 MD 再處理

---


## 先備條件

- [ ] **Node.js 18+** 已安裝
- [ ] Python 3.10+ 已安裝
- [ ] uv 已安裝

---


## 請 OpenCode 幫我執行以下步驟

### 步驟一：安裝 MarkItDown 工具

```bash
uv tool install 'markitdown[xls,audio-transcription]'
```

確認版本：
```bash
markitdown --version
```

### 步驟一-b：安裝 ffmpeg（音訊轉錄所需）

MarkItDown 的音訊轉換（.wav / .mp3）需要 ffmpeg 解碼音訊格式：

```bash
# macOS
brew install ffmpeg

# Ubuntu / Debian
sudo apt install ffmpeg

# Windows
winget install ffmpeg
```

驗證安裝：
```bash
ffmpeg -version
```

### 步驟二：安裝 markitdown skill 檔案

建立目錄：
```bash
mkdir -p ~/.agents/skills/markitdown
```

從本 repo 複製 SKILL.md（`<repo>` 為本懶人包 clone 路徑）：
```bash
cp <repo>/skills/markitdown/SKILL.md ~/.agents/skills/markitdown/SKILL.md
```

複製 convert.py：
```bash
cp <repo>/skills/markitdown/convert.py ~/.agents/skills/markitdown/convert.py
```

### 步驟三：設定 opencode.json 權限

編輯 `~/.config/opencode/opencode.json`，在 `permission.skill` 加入：

```json
"markitdown": "allow"
```

### 步驟四：測試轉換

```bash
python ~/.agents/skills/markitdown/convert.py <任意 PDF 或 DOCX 檔案路徑>
```

### 步驟五：驗證

重啟 OpenCode 後提供一個 PDF 檔案給它，說：
```
幫我解析這個檔案
```

---


## 解除安裝

### 移除 Skill

```bash
rm -rf ~/.agents/skills/markitdown/
```

### 移除 Permission

編輯 `~/.config/opencode/opencode.json`，從 `"permission"` 的 `"skill"` 區塊移除 `"markitdown": "allow"`。

### 移除 CLI 工具

```bash
uv tool uninstall markitdown
```

---


## Trae 對應操作

> 設定落點：技能本體 Trae / OpenCode 共用 `~/.agents/skills/`，複製目錄即可；權限以平台設定為準，落點表見 `install/SKILL.md`。


> 若你使用 **Trae IDE**，以下為對應的安裝/更新/移除步驟。

### 在 Trae 上安裝

1. 選擇安裝層級：
   - **全域（推薦，所有專案可用）**：`~/.agents/skills/markitdown/`
   - **專案（僅當前專案）**：`.agents/skills/markitdown/`

   ```bash
   # 全域
   mkdir -p ~/.agents/skills/markitdown/
   # 或專案
   mkdir -p .agents/skills/markitdown/
   ```
2. 從本 repo 的 `skills/markitdown/SKILL.md` 及 `skills/markitdown/convert.py` 複製到對應目錄
3. 重新載入 Trae（Cmd+R / Ctrl+R）
4. 對 Trae 說「幫我解析這個檔案」，確認可載入

> CLI 工具的安裝方式與 OpenCode 相同（npm/pipx/brew），無需額外步驟。

### 在 Trae 上更新

替換對應目錄中的 `SKILL.md` 內容即可：
- 全域：`~/.agents/skills/markitdown/SKILL.md`
- 專案：`.agents/skills/markitdown/SKILL.md`

### 在 Trae 上移除

```bash
# 全域
rm -rf ~/.agents/skills/markitdown/
# 或專案
rm -rf .agents/skills/markitdown/
```

---
