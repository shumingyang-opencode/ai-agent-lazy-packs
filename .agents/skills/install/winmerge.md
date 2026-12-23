# install/winmerge — WinMerge 檔案/資料夾比較（Windows）

- 類型：本體安裝宣告
- 驅動：由 `install/SKILL.md` 六階段骨架執行（環境檢查 → 工具安裝 → 安裝 → 設定 → 結案確認）
- 技能本體：`skills/winmerge/SKILL.md`（純內容，不含安裝步驟）

## 先備條件

- [ ] Windows 作業系統（WinMerge 僅 Windows）
- [ ] WinMerge 已安裝（未安裝見下方「應用程式取得」流程）

### WinMerge 應用程式取得（未安裝時）

- 檢查方式：`Get-Command WinMergeU.exe -ErrorAction SilentlyContinue` 或 `Test-Path "$env:LOCALAPPDATA\Programs\WinMerge\WinMergeU.exe"`。
- 未安裝 → 以 question 詢問使用者是否要自動安裝：
  - **同意** → `winget install -e --id WinMerge.WinMerge`（user-scope 安裝至 `C:\Users\<user>\AppData\Local\Programs\WinMerge\`）。
  - **不同意** → 提示「請手動至 [winmerge.org](https://winmerge.org) 下載安裝完畢後，再重新運行懶人包安裝」，並中止本宣告（不執行後續步驟）。

## 安裝

- 複製本體 `skills/winmerge/`（SKILL.md + REFERENCE.md + scripts/winmerge-helpers.ps1）至全域 `~/.agents/skills/winmerge/`。
- 權限：opencode.json `permission.skill` 加 `"winmerge": "allow"`。
- 依賴：WinMerge CLI（WinMergeU.exe）。

## 使用前確認

安裝完成後，技能在對話中會以 question 詢問比較範圍（副檔名、排除資料夾等）再執行；CLI 路徑優先使用環境變數 `WINMERGE_HOME`，未設定時回退 `%LOCALAPPDATA%\Programs\WinMerge\WinMergeU.exe`。

## 驗證

`npx skills list -g` 應見 `winmerge`；對話說「幫我比較這兩個資料夾」觸發。

## Trae 對應操作

> 設定落點：技能本體 Trae / OpenCode 共用 `~/.agents/skills/`，複製目錄即可；WinMerge 應用程式為 Windows 專用，Trae IDE 同樣依賴 WinMergeU.exe。平台落點表見 `install/SKILL.md`。