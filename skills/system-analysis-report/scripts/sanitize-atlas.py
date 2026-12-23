#!/usr/bin/env python3
"""Copy Atlas HTMLs to their final names, stripping absolute local paths.

Usage:
  python sanitize-atlas.py --root <abs-workdir> --pair SRC=DST [--pair ...]

For each pair, the --root prefix (in both / and \\ separator forms) is
replaced by its last path component, so reports never leak local
workspace paths. Also replaces the archify CLI absolute path fragment
if present.
"""
import argparse
import pathlib
import re


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True, help="absolute workdir root to strip")
    ap.add_argument("--pair", action="append", required=True, help="SRC=DST (repeatable)")
    args = ap.parse_args()

    root = args.root.rstrip("/\\")
    leaf = pathlib.Path(root).name
    # Sibling paths in embedded resume commands (`--out <workdir>/atlas-x`,
    # `--ir <workdir>/candidates/...`) share only the parent prefix of root,
    # so strip the parent path too, not just the exact root string.
    parent = str(pathlib.Path(root).parent)
    parent_leaf = pathlib.Path(root).parent.name
    repls = [
        (root.replace("\\", "\\\\"), leaf),
        (root, leaf),
        (root.replace("\\", "/"), leaf),
        (parent.replace("\\", "\\\\"), parent_leaf),
        (parent.replace("\\", "/"), parent_leaf),
        (parent, parent_leaf),
    ]
    for pair in args.pair:
        src_s, dst_s = pair.split("=", 1)
        src, dst = pathlib.Path(src_s), pathlib.Path(dst_s)
        text = src.read_text(encoding="utf-8")
        for old, new in repls:
            text = text.replace(old, new)
        text = re.sub(r"[A-Za-z]:(?:\\{1,2}Users\\{1,2}[^\\/:]+\\{1,2}\.agents\\{1,2}skills\\{1,2}archify\\{1,2}bin\\{1,2}archify\.mjs)",
                      "archify.mjs", text)
        text = re.sub(r"/Users/[^/]+/\.agents/skills/archify/bin/archify\.mjs",
                      "archify.mjs", text)
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(text, encoding="utf-8")
        print(dst.name, "root left:", text.count(root),
              "parent left:", text.count(parent),
              "Users-dir left:", text.count("\\\\Users\\\\") + text.count("/Users/"))


if __name__ == "__main__":
    main()
