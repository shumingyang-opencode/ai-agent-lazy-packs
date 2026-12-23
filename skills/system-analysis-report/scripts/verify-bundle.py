#!/usr/bin/env python3
"""Sanity-check a bundled single-file report.

Usage:
  python verify-bundle.py BUNDLE.html --prefix eagle01-mainfw \
      [--default-lang en] [--expect-url-substr pdt_dev_security] \
      [--forbid PlatformDoc] [--forbid eagle01-bootloader]

Checks: nav regex present, <html lang> == default, title present, expected
source-strip URL substring present, forbidden strings absent.
"""
import argparse
import pathlib
import re


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("bundle")
    ap.add_argument("--prefix", required=True)
    ap.add_argument("--default-lang", default="en")
    ap.add_argument("--expect-url-substr", default="")
    ap.add_argument("--forbid", action="append", default=[],
                    help="string that must not appear (repeatable)")
    args = ap.parse_args()

    p = pathlib.Path(args.bundle)
    t = p.read_text(encoding="utf-8", errors="ignore")
    ok = True

    def check(label, cond, extra=""):
        nonlocal ok
        print(("PASS" if cond else "FAIL"), label, extra)
        ok = ok and bool(cond)

    print("bytes", p.stat().st_size)
    plain = f"{args.prefix}-([a-z]+)" in t
    escaped = f"{args.prefix.replace('-', chr(92) + '-')}-([a-z]+)" in t
    check("nav regex", plain or escaped)
    m = re.search(r'<html lang="([^"]+)"', t)
    check("html lang == default", bool(m) and m.group(1) == args.default_lang,
          m.group(1) if m else "none")
    m = re.search(r"<title>([^<]+)</title>", t)
    check("title present", bool(m and m.group(1).strip()), m.group(1) if m else "")
    if args.expect_url_substr:
        check("expected URL substring", args.expect_url_substr in t, args.expect_url_substr)
    for bad in args.forbid:
        check(f"forbidden absent: {bad}", bad not in t, f"count={t.count(bad)}")
    urls = sorted(set(re.findall(r"https?://[^\s\"'<]+", t)))
    docish = [u for u in urls if "PlatformDoc" in u]
    if docish:
        print("WARN PlatformDoc URLs found:", docish[:3])
    print("BUNDLE CHECK:", "PASS" if ok else "FAIL")
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()
