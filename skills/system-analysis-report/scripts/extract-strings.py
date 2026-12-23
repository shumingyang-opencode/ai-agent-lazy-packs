#!/usr/bin/env python3
"""Extract every unique CJK-containing string from Archify candidate JSONs.

Usage: python extract-strings.py <candidatesDir> <out.txt>
Output lines: {string!r}  <= [files...]
Write translation dictionaries (trans_en_*.py / trans_xx_*.py) covering every
line, then run apply-translations.py and require 0 missing.
"""
import json
import pathlib
import re
import sys

CJK = re.compile(r"[\u4e00-\u9fff]")


def main() -> None:
    if len(sys.argv) != 3:
        print("usage: python extract-strings.py <candidatesDir> <out.txt>", file=sys.stderr)
        raise SystemExit(2)
    base = pathlib.Path(sys.argv[1])
    seen = {}
    for fname in sorted(p.name for p in base.glob("*.json")):
        data = json.loads((base / fname).read_text(encoding="utf-8"))

        def walk(v):
            if isinstance(v, str):
                if CJK.search(v):
                    seen.setdefault(v, []).append(fname)
            elif isinstance(v, list):
                for x in v:
                    walk(x)
            elif isinstance(v, dict):
                for x in v.values():
                    walk(x)

        walk(data)
    lines = [f"{s!r}  <= {sorted(set(seen[s]))}" for s in sorted(seen)]
    pathlib.Path(sys.argv[2]).write_text("\n".join(lines), encoding="utf-8")
    print("unique CJK strings:", len(seen))


if __name__ == "__main__":
    main()
