# 工作流：Python 程式碼產出 (General)

本工作流引導從需求到交付的完整 Python 程式碼產出流程，涵蓋架構設計、程式碼實作、靜態驗證與文件補強。
與 `smart-code-reviewer` 的區別：本工作流聚焦於「產出」新程式碼，而非「審查」既有程式碼。

## 產出流程總覽

```
使用者需求 → 階段 0: 需求分析 → 階段 1: 架構設計 → 階段 2: 程式碼實作 → 階段 3: 靜態驗證 → 階段 4: 文件補強 → 交付
```

---

## 階段 0：需求分析

### Step 0.1: 確認需求範圍
1. 確認使用者要建立的是：API Endpoint？Service？Repository/Model？腳本？
2. 確認輸入/輸出規格、資料來源（SQLite table 或外部）。
3. 確認是否有現有程式碼需重構（重構需先理解既有結構再動刀）。

### Step 0.2: 檢查依賴
確認專案 `apps/api/requirements.txt` 中已有的依賴版本，新增依賴時需鎖定版本。

---

## 階段 1：架構設計

### Step 1.1: 決定分層架構
本專案後端強制使用三層架構：

```
apps/api/
├── routes/          # API Route 層：處理 HTTP 請求/回應，呼叫 Service
├── services/        # Service 層：商業邏輯，可獨立單元測試
├── repositories/    # Repository 層：封裝 SQLite 操作
├── models/          # Pydantic models：請求/回應 Schema 驗證
└── utils/           # 共用工具函式
```

### Step 1.2: 設計前先回答
- 這個功能屬於哪一層？（Route / Service / Repository / Model / Util）
- 是否需要新建檔案？還是修改既有檔案？
- SQLite table schema 是否已存在？需要 migration 嗎？

---

## 階段 2：程式碼實作

### Step 2.1: Pydantic Model（若有請求/回應）
```python
from pydantic import BaseModel, Field

class CreateItemRequest(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    value: float = Field(..., gt=0)
```

### Step 2.2: Repository 層（若有資料庫操作）
```python
import sqlite3
from typing import Optional

class ItemRepository:
    """Repository for item database operations."""

    def __init__(self, db_path: str) -> None:
        self._db_path = db_path

    def get_by_id(self, item_id: int) -> Optional[dict]:
        """Retrieve an item by its ID.

        Args:
            item_id: The unique identifier of the item.

        Returns:
            A dict representing the item, or None if not found.
        """
        with sqlite3.connect(self._db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.execute(
                "SELECT * FROM items WHERE id = ?", (item_id,)
            )
            row = cursor.fetchone()
            return dict(row) if row else None
```

### Step 2.3: Service 層
```python
from typing import Optional

class ItemService:
    """Service layer for item business logic."""

    def __init__(self, repository: ItemRepository) -> None:
        self._repo = repository

    def get_item(self, item_id: int) -> Optional[dict]:
        """Retrieve item with business validation.

        Args:
            item_id: The item identifier.

        Returns:
            Item dict or None.
        """
        return self._repo.get_by_id(item_id)
```

### Step 2.4: Route 層
```python
from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/items", tags=["items"])

@router.get("/{item_id}")
async def get_item(item_id: int) -> dict:
    """API endpoint to retrieve an item."""
    service = ItemService(ItemRepository("data.db"))
    item = service.get_item(item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item
```

### Step 2.5: 強制檢查清單（產出時逐項確認）
- [ ] 所有函式有完整 Type Hints（參數 + 回傳值）
- [ ] 無 `Any` 型別（除非有註解說明）
- [ ] SQL 使用參數化查詢（`?` placeholder）
- [ ] 資料庫連線使用 context manager（`with`）
- [ ] 敏感設定從環境變數讀取（非 hardcode）
- [ ] Route 層不直接寫 SQL
- [ ] Service 層不依賴 HTTP 框架（可獨立測試）

---

## 階段 3：靜態驗證

### Step 3.1: 執行型別檢查
對產出的檔案或目錄執行：
```bash
mypy --strict <path>
```

### Step 3.2: 執行補充型別檢查
```bash
pyright <path>
```

### Step 3.3: 執行程式碼品質檢查
```bash
pylint <path>
```

### Step 3.4: 處理檢查結果
- mypy Error → 必須修復才能交付
- pyright Error → 必須修復才能交付
- pylint Error (E) → 必須修復才能交付
- pylint Warning (W) → 建議修復
- pylint Convention (C) → 參考即可

---

## 階段 4：文件補強

### Step 4.1: Docstring 檢查
確認每個類別與公開函式包含 Google-style Docstring：
- `Args:` 描述參數
- `Returns:` 描述回傳值
- `Raises:` 描述可能的例外（若有）

### Step 4.2: 註解檢查
- 註解使用繁體中文
- 只說明「為什麼」（Why），不說「做什麼」（What）
- 程式碼本身應自解釋，無需逐行翻譯

### Step 4.3: 提醒測試
交付時提醒使用者：
> 此功能需補充單元測試（`tests/` or `unit_test/`）。若為 API Endpoint，需補充整合測試（`integration_test/`）。

---

## 注意事項
- 本工作流聚焦於「產出」程式碼，不包含對既有程式碼的 Bug/資安審查（那是 `smart-code-reviewer` 的職責）。
- 產出的程式碼仍須通過階段 3 的靜態驗證才算合格。
- 若使用者要求的是重構既有程式碼，階段 1 需額外花時間理解現有結構後再動手。