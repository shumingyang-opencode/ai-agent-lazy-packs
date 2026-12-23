#!/usr/bin/env python3
"""Check manifest tab files exist and no internal {prefix}-*.html ref dangles.

Usage: python verify-links.py --final-dir DIR --prefix eagle01-mainfw --langs en,zh-TW,zh-CN
"""
import argparse
import json
import pathlib
import re


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--final-dir", required=True)
    ap.add_argument("--prefix", required=True)
    ap.add_argument("--langs", required=True, help="comma-separated language tags")
    args = ap.parse_args()

    base = pathlib.Path(args.final_dir)
    ok = True
    for lang in args.langs.split(","):
        lang = lang.strip()
        manifest = json.loads((base / f"manifest-{lang}.json").read_text(encoding="utf-8"))
        files = {t["file"] for t in manifest["tabs"]}
        for t in manifest["tabs"]:
            if not (base / t["file"]).exists():
                print(f"{lang} MISSING TAB FILE {t['file']}")
                ok = False
        # Only tab navigation refs count; explainer inline-diagram artifact
        # names (e.g. {prefix}-arch.html) are not tabs and must be ignored.
        tab_ids = sorted({t["id"] for t in manifest["tabs"]} | {"report"})
        lang_alt = "|".join(re.escape(x.strip()) for x in args.langs.split(","))
        ref_re = re.compile(
            re.escape(args.prefix) + r"-(?:" + "|".join(re.escape(x) for x in tab_ids) +
            r")(?:-(?:" + lang_alt + r"))?\.html")
        refs = set()
        for t in manifest["tabs"]:
            text = (base / t["file"]).read_text(encoding="utf-8", errors="ignore")
            refs.update(ref_re.findall(text))
        dangling = sorted(r for r in refs if r not in files)
        print(lang, "tabs:", len(files), "internal refs:", len(refs), "dangling:", dangling)
        if dangling:
            ok = False
    print("LINK INTEGRITY:", "PASS" if ok else "FAIL")
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()
