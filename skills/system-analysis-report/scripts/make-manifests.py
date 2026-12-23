#!/usr/bin/env python3
"""Build per-language + unified bundle manifests from a config JSON.

Config schema:
{
  "finalDir": "final",                # dir holding intermediate HTMLs (rel. to cwd or absolute)
  "filePrefix": "eagle01-mainfw",     # files: {prefix}-{tab}-{lang}.html; main: {prefix}-report-{lang}.html
  "defaultLang": "en",
  "languages": ["en", "zh-TW", "zh-CN"],
  "langLabels": {"en": "English"},    # optional override of bundle button labels
  "titles":    {"en": "...", "zh-TW": "..."},
  "hints":     {"en": "..."},
  "navLabels": {"en": {"large": "...", "standard": "...", "compact": "...", "hidden": "..."}},
  "themeLabels": {"en": {"system": "...", "dark": "...", "light": "..."}},
  "sourceStrip": {                     # optional; codeUrl shared, label/note per language
    "codeUrl": "http://.../Branches/pdt_dev_security",
    "perLang": {"en": {"codeLabel": "Code SVN", "note": "..."}}
  },
  "groups": {"fw": {"en": "Firmware"}, "compile": {"en": "Compile"}},   # group key -> label per lang
  "tabs": [
    {"id": "main", "group": "fw", "labels": {"en": "Main Report"}},
    {"id": "overview", "group": "fw", "labels": {"en": "Architecture"}},
    {"id": "atlas", "group": "fw", "labels": {"en": "Atlas Analysis"},
     "atlasFiles": {"en": "x-atlas-en.html", "default": "x-atlas-zh-CN.html"}}
  ]
}
Usage: python make-manifests.py <config.json>
Writes manifest-{lang}.json per language plus manifest-unified.json (for bundle.py).
"""
import json
import pathlib
import sys


def main() -> None:
    if len(sys.argv) != 2:
        print("usage: python make-manifests.py <config.json>", file=sys.stderr)
        raise SystemExit(2)
    cfg = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    final_dir = pathlib.Path(cfg.get("finalDir", "final"))
    if not final_dir.is_absolute():
        final_dir = (pathlib.Path.cwd() / final_dir).resolve()
    final_dir.mkdir(parents=True, exist_ok=True)
    prefix = cfg["filePrefix"]
    default_lang = cfg.get("defaultLang", "en")
    languages = cfg["languages"]
    strip_cfg = cfg.get("sourceStrip") or {}
    strip_per_lang = strip_cfg.get("perLang") or {}

    unified_langs = {}
    for lang in languages:
        tabs = []
        for tab in cfg["tabs"]:
            tid = tab["id"]
            labels = tab.get("labels") or {}
            label = labels.get(lang) or labels.get(default_lang) or tid
            if tid == "atlas" and tab.get("atlasFiles"):
                fname = tab["atlasFiles"].get(lang) or tab["atlasFiles"].get("default")
                if not fname:
                    raise SystemExit(f"atlas tab has no file for language {lang} and no default")
            elif tid == "main":
                fname = f"{prefix}-report-{lang}.html"
            else:
                fname = f"{prefix}-{tid}-{lang}.html"
            group_key = tab.get("group", "")
            group_label = (cfg.get("groups") or {}).get(group_key, {}).get(lang) or group_key
            tabs.append({"id": tid, "file": fname, "label": label, "group": group_label})
        strip = {}
        if strip_cfg:
            per = strip_per_lang.get(lang) or {}
            strip = {
                "codeLabel": per.get("codeLabel", ""),
                "note": per.get("note", ""),
                "codeUrl": strip_cfg.get("codeUrl", ""),
            }
        lang_data = {
            "title": (cfg.get("titles") or {}).get(lang, ""),
            "hint": (cfg.get("hints") or {}).get(lang, ""),
            "tabs": tabs,
            "sourceStrip": strip,
            "themeLabels": (cfg.get("themeLabels") or {}).get(lang, {}),
            "navLabels": (cfg.get("navLabels") or {}).get(lang, {}),
        }
        lang_label = (cfg.get("langLabels") or {}).get(lang)
        if lang_label:
            lang_data["langLabel"] = lang_label
        manifest = {
            "lang": lang,
            "title": lang_data["title"],
            "homeTab": "main",
            "tabsLabel": tabs[0]["label"] if tabs else "",
            "hint": lang_data["hint"],
            "tabs": tabs,
            "navLabels": lang_data["navLabels"],
            "sourceStrip": strip,
            "themeLabels": lang_data["themeLabels"],
        }
        if lang_label:
            manifest["langLabel"] = lang_label
        (final_dir / f"manifest-{lang}.json").write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
        unified_langs[lang] = lang_data
        print("wrote", f"manifest-{lang}.json", len(tabs), "tabs")

    unified = {
        "defaultLang": default_lang,
        "filePrefix": prefix,
        "homeTab": "main",
        "languages": unified_langs,
    }
    (final_dir / "manifest-unified.json").write_text(
        json.dumps(unified, ensure_ascii=False, indent=2), encoding="utf-8")
    print("wrote manifest-unified.json")


if __name__ == "__main__":
    main()
