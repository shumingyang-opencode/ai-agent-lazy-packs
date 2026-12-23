# install/gitlab-personal — 設定個人 GitLab（HTTPS + PAT）

- 類型：設定宣告
- 驅動：由 `install/SKILL.md` 六段骨架執行（環境檢查 → 工具安裝 → 安裝 → 設定 → 結案確認）

## 這個懶人包幫你做什麼

讓 OpenCode 能 commit / push / clone 個人 GitLab.com 倉庫
- 檢查 Git
- 建立 GitLab PAT
- 設定 Git credential store
- Clone 測試 repo 驗證 commit / push

---

## 前置條件

- [ ] **Git** 已安裝
- [ ] 已有 GitLab.com 帳號
- [ ] 電腦可連線至 gitlab.com

---

## 步驟

### 步驟一：建立 GitLab PAT

1. 登入 https://gitlab.com
2. 前往 Settings → Access Tokens
3. 建立新 Token，勾選 `read_repository` 和 `write_repository` scope
4. 複製 Token

### 步驟二：設定 Git Credential Store

```bash
git config --global credential.helper store
```

### 步驟三：Clone 測試 repo 驗證

```bash
git clone https://gitlab.com/<YOUR_USERNAME>/<YOUR_REPO>.git
cd <YOUR_REPO>
echo "# Test" > README.md
git add README.md
git commit -m "Test commit"
git push
```

---

## 完成報告格式

```md
## GitLab (Personal) 設定完成

- Git：已安裝 / 已設定
- GitLab PAT：已設定 / 待設定
- Clone 測試：成功 / 失敗
```

---

## 常見問題

| 問題 | 解法 |
|------|------|
| `fatal: Authentication failed` | PAT 已過期，重新建立 |
| `remote: HTTP Basic: Access denied` | 確認 PAT scope 包含 `write_repository` |

---

## 移除

若不需使用，刪除 `~/.agents/skills/gitlab-personal/` 目錄即可。

---

## 更新紀錄

| 日期 | 版本 | 更新內容 |
|------|------|---------|
| 2026-12-23 | v0.1 | 從 GitHub repo 遷移建立 |