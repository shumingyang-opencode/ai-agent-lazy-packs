#!/usr/bin/env python3
"""Apply a translation dictionary (or zh-TW->zh-CN conversion) to candidate JSONs.

Modes:
  dict        --dict mod.py [--dict mod2.py ...]   exact-string dicts (EN/DICT var)
  simplified  --trans-cn trans_cn.py               module with to_simplified()

Usage:
  python apply-translations.py --candidates DIR --out DIR --lang en \
      --prefix eagle01-mainfw --tab-map tabs.json \
      --output-pattern ".archify/{work}/final/{prefix}-{tab}-{lang}.html" \
      --mode dict --dict dict_en.py
  python apply-translations.py ... --mode simplified --trans-cn trans_cn.py \
      --tw-only "驗證記憶設定..."

Exit codes: 2 = missing dictionary keys (dict mode), 3 = leftover TW-only chars.
--no-locale deletes meta.locale (use for languages without a bundled Viewer
catalog when following the disclosed English-UI fallback).
--translations <catalog.json> injects that flat key->string catalog as
meta.translations (example-catalog languages: ja/de/fr/it/pt). Pair it
with --no-locale; claim a localized Viewer UI only when finalize reports
zero diagnostics (no i18n/translation-coverage gaps).
"""
import argparse
import importlib.util
import json
import pathlib
import re
import sys

CJK = re.compile(r"[\u4e00-\u9fff]")


def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--candidates", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--lang", required=True)
    ap.add_argument("--prefix", required=True)
    ap.add_argument("--tab-map", required=True, help='JSON {candidateFilename: tabId}')
    ap.add_argument("--output-pattern", required=True,
                    help='e.g. ".archify/{work}/final/{prefix}-{tab}-{lang}.html"')
    ap.add_argument("--mode", choices=["dict", "simplified"], required=True)
    ap.add_argument("--dict", action="append", default=[])
    ap.add_argument("--trans-cn", default=None)
    ap.add_argument("--tw-only", default="")
    ap.add_argument("--no-locale", action="store_true")
    ap.add_argument("--translations", default=None,
                    help="JSON catalog file to inject as meta.translations")
    args = ap.parse_args()

    cand = pathlib.Path(args.candidates)
    out = pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    tab_map = json.loads(pathlib.Path(args.tab_map).read_text(encoding="utf-8"))
    fname_re = re.compile(re.escape(args.prefix) + r"-([a-z]+)(?:-[A-Za-z-]+)?\.html")

    table = {}
    to_simplified = None
    if args.mode == "dict":
        if not args.dict:
            ap.error("--mode dict requires at least one --dict")
        for i, p in enumerate(args.dict):
            mod = load_module(p, f"dictmod{i}")
            d = getattr(mod, "EN", None) or getattr(mod, "DICT", None)
            if d is None:
                raise SystemExit(f"{p}: defines neither EN nor DICT")
            table.update(d)
        print(f"dict entries: {len(table)}")
    else:
        if not args.trans_cn:
            ap.error("--mode simplified requires --trans-cn")
        to_simplified = load_module(args.trans_cn, "transcn").to_simplified

    catalog = None
    if args.translations:
        catalog = json.loads(pathlib.Path(args.translations).read_text(encoding="utf-8"))

    missing = set()

    def tr(s):
        if args.mode == "dict":
            if CJK.search(s) and s not in table:
                missing.add(s)
            s = table.get(s, s)
        else:
            s = to_simplified(s)
        return fname_re.sub(rf"{args.prefix}-\1-{args.lang}.html", s)

    def walk(v):
        if isinstance(v, str):
            return tr(v)
        if isinstance(v, list):
            return [walk(x) for x in v]
        if isinstance(v, dict):
            return {k: walk(val) for k, val in v.items()}
        return v

    for fname, tab in sorted(tab_map.items()):
        src = cand / fname
        if not src.exists():
            print(f"SKIP missing candidate {fname}")
            continue
        data = json.loads(src.read_text(encoding="utf-8"))
        new = walk(data)
        if args.no_locale:
            new.get("meta", {}).pop("locale", None)
        else:
            new["meta"]["locale"] = args.lang
        if catalog is not None:
            new["meta"]["translations"] = catalog
        new["meta"]["output"] = args.output_pattern.format(
            prefix=args.prefix, tab=tab, lang=args.lang, work="")
        # collapse accidental double slashes from empty {work}
        new["meta"]["output"] = new["meta"]["output"].replace("//", "/")
        (out / fname).write_text(json.dumps(new, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"wrote {fname} -> tab {tab}")

    if missing:
        print(f"MISSING {len(missing)} source strings:")
        for m in sorted(missing):
            print(" ", repr(m))
        raise SystemExit(2)

    if args.tw_only:
        tw = set(args.tw_only)
        hits = {}
        for p in sorted(out.glob("*.json")):
            for ch in p.read_text(encoding="utf-8"):
                if ch in tw:
                    hits[ch] = hits.get(ch, 0) + 1
        print("leftover TW-only chars:", hits)
        if hits:
            raise SystemExit(3)
    print("DONE")


if __name__ == "__main__":
    main()
