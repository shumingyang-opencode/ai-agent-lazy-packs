---
name: system-analysis-report
description: Builds a complete, multi-language, single-file system/code analysis report (interactive Archify diagrams + explainer + optional Atlas) for firmware, Python, or application codebases from any user-specified source (local path, SVN working copy, Git, GitHub, or GitLab repository). Use whenever the user asks for a complete system/firmware/codebase analysis report, developer guide report, three-block (main/build/test) report, or a trilingual/multi-language bundled HTML report — even if they only mention diagrams, architecture overview, or documenting a whole project. Do not use for a single simple diagram or a one-page explainer alone.
---

# System Analysis Report

Produce ONE bundled HTML report: default page English, language switch in the
title bar, tabs grouped in rows (main subject / build / test), unified theme in
the title bar, per-page style/motion preserved. Author in the primary language
first (default zh-TW), then localize. Never mix test/build analysis into the
main-subject block.

## Main operation (8 stages)

1. **User activates the skill** (trigger match on the description).
2. **Environment check** — Archify + Node prerequisites below; fix or guide
   installation before anything else.
3. **Ask the source root path** via the question tool (any source type).
4. **Ask output languages** via the question tool, multi-select, with
   English / 繁體中文 / 簡體中文 pre-listed as the default selection.
5. **Analysis** — inventory, tab plan, diagrams, Atlas spike, explainer,
   localization (Workflow steps 1-7).
6. **Produce the report file** — manifests + single-file bundle.
7. **Verify the report file** — link/bundle checks + browser screenshots
   (Workflow step 8). Fix and re-verify until clean; never skip.
8. **Finish** — confirm everything passed, report status (languages, tabs,
   Atlas coverage, file path/size, known fallbacks), end the skill.

## Prerequisites — Archify (stage 2: check first, before intake)

This skill is built on the Archify skill. Verify before anything else;
details and install guide in `references/workflow.md` ("Prerequisites").

1. Locate the CLI: `~/.agents/skills/archify/bin/archify.mjs`
   (`%USERPROFILE%\.agents\skills\archify\bin\archify.mjs` on Windows). If the
   environment lists an `archify` skill, its base directory is canonical.
   Record the absolute path; use it in every command.
2. Verify: `node --version` >= 18, then `node <cli> doctor` must end with
   all `[ok]` / "Archify is ready."
3. Missing Archify (or Node < 18): STOP. Guide the user to install
   (Node LTS, then clone `https://github.com/tt-a1i/archify` into
   `~/.agents/skills/archify`), rerun doctor, and only then continue.
   If the user declines, report the blocker — never hand-roll substitute
   HTML or claim finalize gates passed.

## Intake — stages 3-4: ask before authoring (do not skip)

Use the question tool. Defaults in brackets; record answers in the workdir.

1. **Source root path (stage 3)** — ask via the question tool: one option per
   source type (local directory / SVN / Git / GitHub / GitLab), with the
   actual path or URL supplied by the user (its own-answer slot, or a
   prefilled recommended option when the request already named it). Accept
   ANY user-specified source root: local directory, SVN working copy or URL,
   Git checkout, GitHub repo, GitLab repo, or an archive to unpack. Resolve
   it to a local checkout path first (protocol in
   `references/workflow.md`); never analyze a remote URL directly. Record
   origin + revision (SVN rev or 40-char commit SHA) credential-free —
   tokens never enter commands echoed into the report, `meta.repository`,
   or the source strip.
2. **Output languages (stage 4)** — ask via the question tool with
   multi-select enabled, one option per language. List English, 繁體中文,
   簡體中文 first and mark them as the default selection (accepting defaults
   = selecting exactly those three). Then offer tiers from
   `references/translation.md`: bundled-catalog extras (es, ko, ru, th, ar),
   example-catalog languages (ja, de, fr, it, pt), and any other language
   (content fully translated, Viewer UI falls back to English — disclose).
   Warn: each extra language costs a full translation + finalize round and
   ~25 MB of bundle size (more when it reuses a multi-MB Atlas file).
   If the user names company offices/locations, map them to languages and
   present tier-aware picks (bundled/example catalog first, fallback last)
   as tick-box suggestions — never silently add them.
3. **Project type and block names** — firmware template (Firmware / Compile /
   CUNIT) vs generic app template; confirm the three group labels.
4. **Atlas languages** [attempt every detected language]. See
   `references/atlas-protocol.md`.
5. **Internal documents** to integrate, if any (doc folders, README, specs).
   None is fine — say so in the report scope instead of inventing coverage.

## Workflow

Workdir: `.archify/<slug>-report-<YYYYMMDD-HHMMSS>/` with `candidates/`,
`candidates-<lang>/`, `final/`, `doc-images/`. Details: `references/workflow.md`.
Run the Prerequisites check (stage 2, above) before step 1. Workflow steps
1-7 execute stages 5-6 (analysis -> report file); step 8 is stage 7
(verify); step 9 is stage 8 (finish/report status).

1. **Inventory.** Resolve the source to a local checkout first (any source
   type — see `references/workflow.md` "Source resolution"), record its
   identity, then file counts excluding build artifacts, entry points, module
   map, document list, and any user-declared exclusions. Verify same-name
   trees byte-for-byte before treating them as variants.
2. **Tab plan.** Freeze the tab list per block before authoring. Main block is
   the most detailed. Templates in `references/workflow.md`.
3. **Author primary-language diagrams.** One Archify candidate JSON per tab;
   `finalize` each with `--quality` matching `meta.quality_profile`, `--json`.
   Non-zero exit is never success. On rerun after browser-check ran, pass
   `--out-dir <workdir>/review-<n>` (evidence-path-conflict otherwise).
4. **Atlas spike** per selected language (`references/atlas-protocol.md`).
   Include an Atlas tab only when analysis succeeds with analyzed files > 0;
   sanitize absolute paths with `scripts/sanitize-atlas.py`.
5. **Explainer main report.** Conclusion first; panels for overview,
   document traceability, audit, coverage, block-grouped checklist (required
   when internal documents exist). Embed only verified-format images.
   Finalize, then (zh-TW only) run `scripts/patch-zhtw-catalog.py`.
6. **Localize.** Follow `references/translation.md`. Diagrams: extract strings
   (`scripts/extract-strings.py`), write dictionaries, apply with
   `scripts/apply-translations.py` (missing keys must be 0), finalize every
   variant, repair label collisions by shortening labels / shifting `y`.
   Explainer: translate the whole draft per language (not dictionary-applied).
   Example-catalog languages (ja/de/fr/it/pt): omit `meta.locale` on diagrams
   and attach the catalog via `apply-translations.py --translations` (or fall
   back to English UI — either way disclose in the hint); set the explainer
   draft `@meta locale=en` so reader controls stay English. See
   `references/translation.md`.
7. **Manifests + bundle.** Write a config JSON (schema in
   `references/workflow.md`), run `scripts/make-manifests.py`, then
   `scripts/bundle.py <finalDir>/manifest-unified.json <out.html>`.
8. **Verify the report file (stage 7; all must pass).**
   - `scripts/verify-links.py` exit 0 for every language.
   - `scripts/verify-bundle.py` PASS (default lang, nav regex, URL rules).
   - Browser screenshots at 1920x1080: default page, one non-default
     language, Atlas tab, light theme. Serve via localhost
     (`python -m http.server`) — browser tools block `file:` URLs.
9. **Finish (stage 8).** Open the bundle for the user, summarize tab/language/coverage
   numbers, link the single HTML as the last line. Stop here — publishing the
   report anywhere is the user's own step, outside this skill.

## Scripts (in this skill's `scripts/`)

| Script | Purpose |
|---|---|
| `make-manifests.py` | Config JSON -> per-lang + unified manifests |
| `bundle.py` | Intermediates -> one interactive single HTML (manifest-driven) |
| `extract-strings.py` | Unique CJK strings from candidate JSONs |
| `apply-translations.py` | Dict or zh-CN simplified conversion -> variant candidates |
| `trans_cn.example.py` | Copy/adapt template for zh-TW->zh-CN conversion |
| `verify-links.py` | Tab files exist; no dangling tab refs |
| `verify-bundle.py` | Default lang / regex / URL strip checks |
| `patch-zhtw-catalog.py` | Traditionalize explainer UI chrome (zh-TW only) |
| `sanitize-atlas.py` | Strip absolute paths from Atlas HTMLs |

## Hard rules

- Authored content never falls back to another language. UI-only fallback
  (e.g. Japanese Viewer) must be disclosed in the report hint.
- Missing translation keys = stop and fix the dictionary; never ship a
  mixed-language variant.
- Source strip shows only URLs the user approved for display.
- Read `references/pitfalls.md` before authoring candidates — it encodes the
  expensive lessons from two full production runs.

## References

- `references/workflow.md` — inventory, tab templates, explainer panels,
  manifest config example, screenshot + SVN protocols
- `references/atlas-protocol.md` — per-language Atlas spike protocol
- `references/translation.md` — language tiers, three translation tracks
- `references/pitfalls.md` — known failure modes and fixes
