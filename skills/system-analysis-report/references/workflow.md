# Workflow details

## Table of contents
- Prerequisites: Archify installation
- Source resolution
- Inventory
- Tab templates
- Explainer required panels
- Manifest config example
- Screenshot verification protocol

Main operation (SKILL.md): 1 activate -> 2 prerequisites check -> 3 ask
source root path -> 4 ask output languages (multi-select, defaults en /
zh-TW / zh-CN) -> 5 analysis -> 6 produce report file -> 7 verify file ->
8 finish and report status. The sections below map onto those stages:
Prerequisites = stage 2, Source resolution = stage 3, Screenshot
verification = stage 7.

## Prerequisites: Archify installation

This skill cannot produce its diagrams without Archify. Check first; record
the chosen CLI absolute path and Archify version (`skill-release.json`) in
the workdir notes, and use that absolute path in every later command.

Check (Windows PowerShell):

```
node --version    # must be >= 18 (archify package.json engines)
Test-Path "$env:USERPROFILE\.agents\skills\archify\bin\archify.mjs"
node "$env:USERPROFILE\.agents\skills\archify\bin\archify.mjs" doctor
```

POSIX equivalent: `~/.agents/skills/archify/bin/archify.mjs`. Doctor must
end with all `[ok]` and "Archify is ready." If the environment exposes an
`archify` skill, its base directory is the canonical install location.

If missing or doctor fails — guide the user (execute installs only with
their consent), in this order:

1. **Node.js >= 18**: install the LTS from nodejs.org; Windows shortcut:
   `winget install OpenJS.NodeJS.LTS`. Reopen the shell afterwards.
2. **Git** (only if needed for step 3): `winget install Git.Git` on Windows,
   or git-scm.com / the OS package manager.
3. **Archify skill package**: clone into the skills directory —
   `git clone https://github.com/tt-a1i/archify "$env:USERPROFILE\.agents\skills\archify"`
   (POSIX: `~/.agents/skills/archify`). If the target exists and is
   non-empty, do not overwrite; ask the user. Copying a released skill
   package folder there via the user's skills installer is equivalent.
4. **Verify**: rerun `doctor`; optionally smoke-test
   `node <cli> demo <tempdir>`.

If the user declines installation, stop and report the blocker plainly.
Never fabricate finalize results or hand-roll look-alike HTML.

Atlas C/C++ additionally needs a 64-bit Python + libclang (see
`atlas-protocol.md`); other Atlas languages need no extra installs.

## Source resolution

Accept ANY user-specified source. Resolve it to a local checkout path before
anything else; never analyze a remote URL directly (diagrams and Atlas both
need local files). Record a credential-free origin + revision in the workdir
notes; only approved URLs may appear in the report source strip.

- **Local path**: use as-is; record the absolute path. Atlas analyzes the
  working tree including uncommitted changes — note dirty state in scope.
- **SVN working copy**: prefer the existing WC; `svn update` first only when
  stale and the user agrees. Record URL, WC revision, last-changed revision
  (source strip cites content revision, not WC revision).
- **SVN URL only**: `svn checkout`/`export` into `<workdir>/src` (export when
  `.svn` metadata is unneeded); record the revision.
- **Git local clone**: record credential-free origin, branch, HEAD 40-char
  SHA, and dirty status.
- **GitHub / GitLab remote**: prefer an existing local clone when the user
  points to one; otherwise clone into `<workdir>/src` (shallow
  `--depth 1 --branch <branch>` is fine unless history is needed). Auth only
  via preconfigured credential helpers / `gh` / `glab` — NEVER embed tokens
  or passwords in clone URLs (they echo into shell output and can leak into
  the report). Strip userinfo from any recorded origin. Follow the user's
  global multi-account rules for GitHub (ask which account before remote
  operations when unspecified).
- **Archive / other**: unpack into `<workdir>/src` and treat as local path.

## Inventory

1. Record the resolved source identity from "Source resolution" above.
2. Count source files excluding build artifacts and VCS dirs; break down by
   top-level area and extension. Record representative entry points with
   `path:line` anchors — diagrams cite these, so they must be read, not guessed.
3. If two trees share file names (e.g. `kernel/` vs `kernel_4000/`), compare
   byte-for-byte (hash every common file) before describing them as variants.
   Identical trees are duplicates: say so in one card and move on.
4. List internal documents with sizes; note user-declared exclusions (pages
   the user removed in review must never reappear).
5. Check for `.com`/`.src`-style included fragments, generated code, and
   vendored libraries — they affect both diagram facts and Atlas feasibility.

## Tab templates

Three rows, always separated: subject block first and most detailed, then
build, then test. Test/build content never appears inside subject tabs.

Firmware template (proven tab set):
- Subject: main, tree, overview, bootflow, sequence (dispatch), lifecycle,
  dataflow, memory (ERD, standard quality), security deep dive, domain deep
  dive (e.g. HCMD), trust/boundary, atlas
- Compile: buildflow, compilearch
- CUNIT: cunitflow, cunitarch

Generic app/Python template:
- Subject: main, tree, overview, entryflow, sequence (core call chain),
  lifecycle (state), dataflow, memory/models (ERD), security/boundary, atlas
- Build: buildflow, buildarch
- Test: testflow, testarch

Diagram quality: `showcase` default; dense ERD starts at `standard`.
Explainer holds at most 4 inline diagrams — keep the rest as standalone tabs.

## Explainer required panels

When internal documents exist, the main report must let an internal reader
understand the system from the report alone:

1. Conclusion + up to 4 reasons, `@answer` scope, `@source` anchors
2. Overview: compact architecture + key facts + 1 document figure if available
3. Document traceability table: claim -> code counterpart -> status badge
4. Report map linking panels and standalone tabs
5. Subject deep-dives (boot/entry, security, memory/settings, command/API)
6. Build block panel + caveats callout (incl. "no compile_commands" style truths)
7. Test block panel + honest verification-standard callout
8. Function/module inventory appendix with counted @func-style tallies
9. Encoding/error-code reference panel when the system has one
10. Section-by-section document audit (claim vs code vs verdict)
11. Document coverage table: every document element -> landing spot -> disposition
12. Block-grouped handover checklist (subject items first)

Verify embedded image magic bytes vs extension before finalize (JPEG bytes
named .png fail validation — copy with the correct extension).

## Manifest config example

```json
{
  "finalDir": ".archify/<work>/final",
  "filePrefix": "eagle01-mainfw",
  "defaultLang": "en",
  "languages": ["en", "zh-TW", "zh-CN"],
  "titles": {"en": "...", "zh-TW": "...", "zh-CN": "..."},
  "hints": {"en": "... disclose Atlas UI borrowing and ja fallback here ..."},
  "navLabels": {"en": {"large": "Large", "standard": "Standard", "compact": "Compact", "hidden": "Hide"}},
  "themeLabels": {"en": {"system": "System", "dark": "Dark", "light": "Light"}},
  "sourceStrip": {
    "codeUrl": "http://.../Branches/pdt_dev_security",
    "perLang": {"en": {"codeLabel": "Code SVN", "note": "content revision rNNNNN"}}
  },
  "groups": {
    "fw": {"en": "Firmware", "zh-TW": "Firmware", "zh-CN": "Firmware"},
    "compile": {"en": "Compile"},
    "cunit": {"en": "CUNIT (UT/IT)"}
  },
  "tabs": [
    {"id": "main", "group": "fw", "labels": {"en": "Main Report"}},
    {"id": "overview", "group": "fw", "labels": {"en": "Architecture"}},
    {"id": "atlas", "group": "fw", "labels": {"en": "Atlas Analysis"},
     "atlasFiles": {"en": "<prefix>-atlas-en.html", "default": "<prefix>-atlas-zh-CN.html"}}
  ]
}
```

Run from the workdir: `python <skill>/scripts/make-manifests.py <config.json>`
then `python <skill>/scripts/bundle.py <finalDir>/manifest-unified.json <out.html>`.
Fresh opens default to `defaultLang`; `#/{lang}/{tab}` deep links are honored;
language choice is intentionally not persisted.

## Screenshot verification protocol

Browser tools block `file:` URLs. Serve the report dir:

```
python -m http.server <port> --bind 127.0.0.1 --directory <report-dir>   # background, long timeout
```

Then drive the browser at 1920x1080. Capture at least: default (English)
page, one non-default language main page, Atlas tab, light-theme diagram tab.
Read the PNGs back and check: title bar groups, source strip only on main,
no overlapping labels, UI language as expected. Stop the server afterwards
(PID known from the background shell) — the deliverable is the file itself.

Large bundles (100MB+) render late, especially in background tabs:
navigate with `keepVisible`, `wait_for` the shell tab label with a long
timeout (120-300s), then settle a few more seconds before screenshotting.
Byte-identical screenshots across different tabs mean you captured too
early (only the title bar had rendered) — re-wait and retake. When a
post-finalize click injection is used (e.g. architecture-viewer buttons
redirected to the Atlas tab), prove it with a click + URL-change check in
the screenshot pass, not by inspection alone.
