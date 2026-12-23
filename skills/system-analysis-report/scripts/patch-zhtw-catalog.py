"""Traditionalize Archify's simplified-Chinese explainer UI catalog in place.

Usage: python patch-zhtw-catalog.py <zh-TW-report.html>
Keeps a .pristine.html backup beside the target on first run. Content is
already Traditional; the simplified strings below occur only in UI chrome.
"""
import pathlib
import shutil
import sys

if len(sys.argv) != 2:
    print("usage: python patch-zhtw-catalog.py <zh-TW-report.html>", file=sys.stderr)
    raise SystemExit(2)
base = pathlib.Path(sys.argv[1])
pristine = base.with_name(base.stem + ".pristine" + base.suffix)
if not pristine.exists():
    shutil.copy2(base, pristine)
    print("pristine backup:", pristine.name)

REPLS = [
    ("缩放、搜索节点、追踪路径和上下游，导出图片或动画", "縮放、搜尋節點、追蹤路徑和上下游，匯出圖片或動畫"),
    ("会一并复制页面、面板位置和 ID，agent 可以只改这一块。", "會一併複製頁面、面板位置和 ID，agent 可以只改這一塊。"),
    ("请用 Archify 的面板替换（patch explainer）只更新这个面板，保留它的 ID。", "請用 Archify 的面板替換（patch explainer）只更新這個面板，保留它的 ID。"),
    ("你的每一颗 Star，都是我们持续开源打磨的最大动力。", "你的每一顆 Star，都是我們持續開源打磨的最大動力。"),
    ("把你想理解、规划或分享的事，变成可以互动的可视化作品。", "把你想理解、規劃或分享的事，變成可以互動的可視化作品。"),
    ("哪里没看懂，或者希望这块补充什么？", "哪裡沒看懂，或者希望這塊補充什麼？"),
    ("已复制，粘贴给 agent 即可", "已複製，貼給 agent 即可"),
    ("正在打开交互图…", "正在打開互動圖…"),
    ("反馈问题或功能建议", "回饋問題或功能建議"),
    ("在 GitHub 给 Archify 点 Star", "在 GitHub 給 Archify 按 Star"),
    ("如果 Archify 帮到了你", "如果 Archify 幫到了你"),
    ("打开交互图", "打開互動圖"),
    ("复制邮箱地址", "複製郵箱地址"),
    ("发邮件反馈", "寄郵件回饋"),
    ("追问这段", "追問這段"),
    ("复制追问", "複製追問"),
    ("没看懂这块", "沒看懂這塊"),
    ("展开讲讲", "展開講講"),
    ("举个例子", "舉個例子"),
    ("依据是什么？", "依據是什麼？"),
    ("默认", "預設"),
    ("结论", "結論"),
    ("适用于", "適用於"),
    ("来源", "來源"),
    ("打印 / PDF", "列印 / PDF"),
    ("长图", "長圖"),
    ("体积最小", "體積最小"),
    ("兼容最好", "相容最好"),
    ("导出", "匯出"),
    ("样式", "樣式"),
    ("简洁", "簡潔"),
    ("杂志", "雜誌"),
    ("产品", "產品"),
    ("系统", "系統"),
    ("浅色", "淺色"),
    ("关闭", "關閉"),
    ("图的结构", "圖的結構"),
    ("结构改动", "結構改動"),
    ("删除", "刪除"),
    ("复制", "複製"),
    ("已复制", "已複製"),
    ("逐条看消息", "逐條看訊息"),
    ("结束", "結束"),
    ("追问", "追問"),
    ("页面", "頁面"),
    ("问题", "問題"),
    ("反馈", "回饋"),
    ("点个 Star", "按個 Star"),
    ("搜索节点", "搜尋節點"),
    ("追踪路径", "追蹤路徑"),
]

text = base.read_text(encoding="utf-8")
total = 0
for old, new in sorted(REPLS, key=lambda kv: -len(kv[0])):
    n = text.count(old)
    if n:
        text = text.replace(old, new)
        total += n
        print(f"{old!r} x{n}")
base.write_text(text, encoding="utf-8")
print("total replacements:", total)
print("leftover check 结论:", text.count("结论"), " 导出:", text.count("导出"), " 系统:", text.count("系统"))
