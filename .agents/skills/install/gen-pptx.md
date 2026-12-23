# install/gen-pptx — 工程導向可編輯簡報產製

- 類型：本體安裝宣告
- 驅動：由 `install/SKILL.md` 六階段骨架執行（環境檢查 → 工具安裝 → 安裝 → 設定 → 結案確認）
- 技能本體：`skills/gen-pptx/SKILL.md`（純內容，不含安裝步驟）

## 安裝

- 複製本體 `skills/gen-pptx/`（SKILL.md、build_deck.js、generate.js、package.json）至全域。
- 依賴：Node ≥18；`npm install`（package.json 宣告，node_modules 不入 repo，由本宣告安裝）。

## 驗證

`npx skills list -g` 應見 `gen-pptx`；對話觸發詞見本體 description。
