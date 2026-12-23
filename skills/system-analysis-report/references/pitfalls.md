# Pitfalls (learned from production runs)

## Authoring / finalize

- Assuming Archify lives at a cwd-relative `bin/archify.mjs` (or guessing):
  commands fail or hit the wrong install. Always resolve and record the
  absolute CLI path from the Prerequisites check (`doctor` must pass) —
  see `workflow.md` "Prerequisites: Archify installation".

- Bare `*` in explainer prose/tables (e.g. `access_*`, `NT*`) fails
  `explainer/inline-emphasis`. Write "family/series" wording or escape `\*`.
  Same for bare `<` in prose — backtick comparisons.
- Self-managed GitLab HTTPS origins with a port or non-canonical host fail
  validation (`repository-evidence/links-unsupported`) even with
  `provider: "gitlab"`. Supported fix: add `link_mode: "local-only"` to
  `meta.repository` (URL + revision retained; evidence still verified
  locally via `--repo-root`). Disclose local-only links in the hint; the
  manifest source strip URL is a separate, unaffected field.
- Image extension must match magic bytes. A JPEG named `.png` fails
  `explainer/asset-format`. Check the first bytes; rename the copy to `.jpg`.
- Rerunning finalize to an output that already owns browser-check evidence
  fails with `viewer/evidence-path-conflict`. Pass `--out-dir <workdir>/review-<n>`.
- English variant labels are wider: tree roots collide
  (`viewer/primary-label-collision`) and sequence notes overlap
  (`sequence/note-overlap`, needs ~44px per rendered note line). Shorten
  variant labels; shift later messages down. Fix variants only — the
  primary-language candidate stays untouched.
- Writing warnings count '.' in filenames/code spans as sentence ends.
  Split paragraphs and avoid filename-heavy sentences in English prose.
- Workflow `col` maxes at 5 (`schema/maximum`): an 8-step main path cannot
  be one node per column. Reuse columns across lanes or merge steps first.
  When a diagnostic carries `evidence.verifiedRepair`, apply its complete
  placement changes together instead of guessing offsets.
- Anti-parallel lane edges cross (`composition/proper-crossing`): an edge
  going lane A->B in the same x-range as B->A will cross in most variants.
  Shortening node labels (the sanctioned variant-only fix) usually clears
  it; route/bias/channel pins usually just move the crossing.
- Every non-primary language can fail `lifecycle/too-wide` (1395px budget),
  not just English. Pre-shorten lifecycle transition labels in dictionaries
  for Latin/CJK variants (one-word forms: open / send / done / report),
  and shorten state sublabels before first finalize.

## Translation

- zh-CN char conversion alone produces wrong terms (資料->资料 is fine,
  but 模組/韌體/執行緒/設定 need phrase overrides). Always run the
  `--tw-only` leftover check plus term spot-counts.
- A single wrong dictionary key (one character off) silently ships mixed
  language; `apply-translations.py` exit 2 exists to catch exactly this.
- Explainer inline-diagram artifact names (`{prefix}-arch.html`) can collide
  with naive link regexes in verifiers. `verify-links.py` anchors on tab ids.
- Dictionary modules must define `EN` (or `DICT`); `JA`/`KO` variables are
  ignored by `apply-translations.py`.
- Windows: never pass `--tw-only` Chinese literals on the PowerShell command
  line (cp950 corrupts them). Invoke the script via `subprocess` arg list
  from a `.py` file, building the tw-only string from `trans_cn.CHARS`.
- Omitting `@meta locale` on a non-bundled explainer (ja/de/nl) falls the
  reader chrome back to Chinese, not English. Set `@meta locale=en`;
  authored prose stays in the target language.
- Adding a language later (incremental) costs the same round as intake:
  dictionary + N finalizes + explainer + manifest/bundle rebuild +
  verify-links for ALL languages + fresh screenshots. A routed-but-shared
  Atlas file is embedded once per language instance, so bundle growth can
  exceed the ~25MB/language rule when the Atlas is multi-MB.

## Atlas

- `code-analysis prepare` rejects `--json`. Parse its stdout summary.
- Absolute local paths leak into Atlas HTML (repo root, username). Always
  sanitize and grep before bundling. Grep must include double-backslash
  (JSON-escaped) forms and sibling `--out`/`--ir` paths sharing only the
  workdir parent prefix — `sanitize-atlas.py` now strips parent too, but
  re-grep for `Users`, the workspace folder name, and the workdir slug.
- A detected language that lives only in a vendored library (e.g. ts files
  entirely under a bundled Blockly copy) should not get its own Atlas tab:
  keep the largest first-party language and disclose the rest from the
  prepare summary's `coverage.otherLanguages`.
- C/C++ parse errors usually mean an unpatched nested include in the COPY
  (`.inc` files including `.com` fragments). Read `raw-facts.json` parse_errors.

## Shell / VCS (Windows)

- Set `$env:PYTHONIOENCODING="utf-8"`; put Chinese text in files, never in
  inline `python -c` strings (cp950 corruption).
- No Unix-isms in PowerShell (`&&`, `2>/dev/null`, `head`...). Verify
  Chinese by reading files back, not by terminal rendering.

## Verification

- Browser tools block `file:` URLs (playwright and browse alike). Serve the
  report folder over 127.0.0.1 with a long-timeout background server, then
  screenshot; stop the server by PID when done.
- `wait_for` text searches may miss iframe (srcdoc) content. Snapshot or
  screenshot instead of trusting a text wait.
- Default-language and deep-link behavior must be tested in a FRESH page:
  theme/nav-size persist in localStorage by design, language does not.
- Large bundles (100MB+) render late in background tabs: screenshots taken
  right after `load` show only the title bar, and successive captures can
  be byte-identical. Open with `keepVisible`, `wait_for` the tab label with
  a long timeout, settle a few seconds, then screenshot. Byte-identical
  screenshots across tabs = captured too early, not a pass.
- Architecture-diagram "Code Analysis" buttons are static info popups
  ("runs locally" + copy-prompt) in generated HTML; inside the bundle they
  cannot launch a diagnosis. Sanctioned fix: post-finalize injection into
  architecture artifacts (overview/security/buildarch, all languages) of a
  capture-phase click handler on `.analysis-entry` that sets
  `parent.location.hash = '#/<lang>/atlas'` (guard with a marker attribute
  for idempotence), then re-verify by actually clicking in the bundle
  screenshot. Diagnosis itself lives in the IR-aligned Atlas tab.
