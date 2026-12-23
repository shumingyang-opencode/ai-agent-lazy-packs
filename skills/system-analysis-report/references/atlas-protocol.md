# Atlas protocol (Archify code-analysis)

Atlas is a Firmware/subject-block tab. Attempt it by default for every
detected language; include the tab only when preparation succeeds with
analyzed files > 0. Never modify the user's real working copy for analysis
adaptation — work on a local copy.

## Command shapes

```
node <archify>/bin/archify.mjs code-analysis prepare <repo> --out <dir> \
  --language <lang> --locale en|zh-CN [--config <analysis.config.json>]
```

- `--locale` accepts only `en|zh-CN`. Other report languages borrow the
  English (or, for Chinese content, zh-CN) Atlas UI — disclose in the hint.
- Do NOT pass `--json` to `prepare` (it errors). Parse the JSON summary it
  prints to stdout instead.
- Mixed-language repos: pass `--language` explicitly (ts covers JS+TS).
  The summary's `coverage.otherLanguages` lists the rest; run once per
  selected language and add one Atlas tab per succeeded language
  (e.g. `atlas`, `atlas-py`) or keep the largest and disclose the rest.

## Per-language notes

| Lang | Adapter need | Notes |
|---|---|---|
| py | none (pyright parser) | Exclude venv/.venv/site-packages (default). Watch timeouts on huge repos. |
| ts | project tsconfig if present | JS+TS together under `ts`. |
| java | no JDK required | Conservative dependency resolution; syntax-level coverage. |
| go / rust | toolchain detection | Skip with a disclosed note if the toolchain is missing. |
| c / cpp | compile_commands + libclang | See synthetic-database protocol below. |

## C/C++ synthetic compile database (proven)

1. Copy only the needed trees (kernel/hal/inc style roots) to a local
   workdir copy; prune `.svn`, `build/`, objects. Never touch the original.
2. In the COPY only: rename `.src`/`.com` fragments to `.inc` and patch
   `#include "...src"`/`"...com"` references in `.c/.h/.inc` files.
3. Hand-write `compile_commands.json` for 2-3 representative translation
   units: `clang -x c -std=gnu99 -target arm-none-eabi -nostdinc` + `-I`
   for every real include dir + project `-D` defines from the build system.
4. Analysis config: `{"include": ["**/*.c","**/*.h","**/*.inc",...],
   "cpp": {"compileCommands": "compile_commands.json", "timeoutMs": 300000}}`.
5. Environment (Windows): 64-bit Python + libclang -
   `ARCHIFY_CPP_PYTHON=<py64>\python.exe`,
   `ARCHIFY_LIBCLANG=<py64>\Lib\site-packages\clang\native\libclang.dll`.
6. If a TU still fails to parse, read `analysis/raw-facts.json`
   `parse_errors` (e.g. an unpatched nested include), fix the copy, rerun.

## After prepare

1. Record coverage: analyzed files, parse errors, findings by severity.
2. Sanitize: `scripts/sanitize-atlas.py --root <abs copy root>
   --pair <out>/analysis/repo.analysis.html=<finalDir>/<prefix>-atlas-<lang>.html`.
   Confirm zero occurrences of the absolute root and the username.
3. In the manifest, route Atlas tabs via `atlasFiles` (per language, with a
   `default` fallback file). Korean/Japanese/German etc. tabs reuse the
   English or zh-CN Atlas file — that is expected, not a missing file.

## Vendored-only languages

Inventory first: if a detected language's files live entirely under a
vendored library (e.g. ts sources inside a bundled Blockly copy), do not
generate an Atlas for it. Keep the largest first-party language and disclose
the rest from the prepare summary's `coverage.otherLanguages` counts (in the
hint or explainer scope) — vendored coverage would mislead readers about
first-party code.

## Second locale (en) + IR alignment

Generating the `en` Atlas as a second locale is cheap relative to diagrams
and pays off: route it per language in `atlasFiles`
(`{"en": "<prefix>-atlas-en.html", "default": "<prefix>-atlas-zh-CN.html"}`)
and update the en hint (other languages still borrow zh-CN). For the
aligned diagnosis, pass the overview candidate that matches the output
locale: `code-analysis prepare <repo> --out <dir> --language <lang>
--locale en|zh-CN --ir <candidates-<lang>>/…-overview.json`. Success signals
in the summary JSON: `diagram` non-null, `counts.offDiagram` small.
`coverage.ambiguousModules` lists modules mapped to several components —
their per-component finding badges then share counts; disclose, do not
edit counts by hand. Aligned files are larger (~9MB vs ~5MB), and the
bundle embeds one copy per routed language instance.

## Traditional Chinese Atlas (post-conversion)

Bauify locales are only `en|zh-CN`, but a zh-TW Atlas can be produced by
post-conversion (proven in production):

1. Regenerate with `--locale zh-CN --ir <primary zh-TW overview candidate>`
   so embedded diagram labels start out Traditional.
2. Parse the `bauify-analysis` JSON script block and convert ONLY
   `ui.messages` values, `tasks`, and `architectureBrief` with a
   simplified->Traditional converter: reverse `trans_cn` char map plus
   phrase overrides for Taiwan terms (信息->資訊, 文件->檔案, 模块->模組,
   函数->函式, 设置->設定, 项目->專案, 数据->資料, 验证->驗證).
   NEVER convert `snippets` (verbatim source excerpts) or `components`
   (already Traditional from the IR candidate).
3. Re-embed the JSON (escape `</` as `<\/`), convert Chinese text outside
   the bauify block the same way, keep the internal locale/`lang="zh-CN"`
   (bauify catalog selection), then sanitize absolute paths as usual.
4. Route it in `atlasFiles` as `"zh-TW": "<prefix>-atlas-zh-TW.html"`.
   Verify with a residual-simplified-char scan scoped outside `snippets`
   and a browser screenshot of the tab.
