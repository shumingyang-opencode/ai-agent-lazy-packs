# Translation strategy

## Language tiers (present these in the intake questionnaire)

Exact locale tags only (`zh-TW`, not `zh-Hant`; `ko`, not `ko-KR`).

| Tier | Languages | Diagram Viewer UI | Explainer UI |
|---|---|---|---|
| Default | en, zh-TW, zh-CN | bundled catalog | en/zh controls |
| Bundled catalog | es, ko, ru, th, ar | full native catalog | English controls |
| Example catalog | ja, de, fr (partial), it, pt | reusable `examples/locales/*.json` via `meta.translations`, or fallback | English controls |
| Any other | user-specified (vi, id, hi, he, nl...) | fallback: omit locale, disclose English UI | English controls |

- Arabic (ar) is RTL: budget extra layout verification (labels, arrows).
- Atlas UI exists only in en/zh-CN for every tier (see atlas-protocol).
- The bundle shell (title bar buttons, hints, source strip) is localized by
  us for every selected language via the manifest config.

## Three tracks

1. **Same-script conversion (zh-TW -> zh-CN only).** Copy
   `scripts/trans_cn.example.py` to the workdir and adapt PHRASES (terminology:
   firmware->固件, thread->线程, register->寄存器, mask->掩码...) and CHARS.
   Apply with `apply-translations.py --mode simplified --tw-only "<TW-only chars>"`;
   leftover chars must be empty. Spot-check counts of key terms afterwards.
   On Windows, never put the `--tw-only` literal on the PowerShell command
   line (cp950); invoke via a `subprocess` arg list from a script file,
   building the string from `trans_cn.CHARS` keys.
2. **Full dictionary (en, ko, ja, de, ...).** Author in zh-TW first, extract
   with `scripts/extract-strings.py`, write `trans_<lang>.py` dicts covering
   EVERY extracted string, apply with `--mode dict` (exit 2 = missing keys,
   fix the dict — never ship mixed language), finalize, then fix label
   collisions in the variant candidates only (shorten labels, shift `y`).
3. **Explainer drafts.** Translate the whole markdown per language by hand
   (same ids/directives). Then zh-TW only: run
   `scripts/patch-zhtw-catalog.py <report-zh-TW.html>` to traditionalize the
   simplified-Chinese reader chrome (keeps a `.pristine.html` backup).

## Example-catalog languages (ja, de, fr, it, pt)

Diagrams: translate all authored copy, delete `meta.locale`, and attach the
example catalog with `apply-translations.py --translations <archify>/examples/locales/<lang>.json`
(flat key->string catalog, 490 keys; schema caps at 600 keys / 400 chars per
value). Only claim a localized Viewer UI after a finalize with zero
diagnostics (no `i18n/translation-coverage` gaps); otherwise fall back to
plain `--no-locale` English UI and disclose it in the manifest hint and the
handover summary. The explainer draft must set `@meta locale=en` for these
languages (omitting locale falls the reader chrome back to Chinese).
Japanese follows this same path — it is not a special case.

## Incremental addition and location-based picks

Adding languages after the first bundle is the same round as intake:
dictionary (extracted CJK strings are fixed by the primary candidates) ->
apply -> finalize variants -> whole-draft explainer -> append languages,
titles, hints, nav/theme/group/tab labels in the manifest config ->
rebuild manifests + bundle -> verify-links for ALL languages -> fresh
screenshots including one new-language page. Expect the bundle to grow by
the full Atlas file size for each language routed to a shared Atlas file.

When the user names company offices, map countries to candidate languages
(e.g. JP->ja, KR->ko, DE->de, BE/NL->nl, NO->nb, IN->en already covered)
and present them as tick-box suggestions ordered by tier cost (bundled,
then example catalog, then fallback) and site type (R&D before sales-only).
Never auto-add them.

## Cost control

- Each added language = 1 dictionary pass + N diagram finalizes + 1 explainer
  + bundle growth (~25 MB per language at firmware-report scale, plus one
  full copy of any shared multi-MB Atlas file routed to that language).
- Keep new-language node labels short; verbose languages (German) collide
  first. Fix collisions in the variant, never by deleting facts.
- Semantic quality is the author's responsibility: missing-key and residue
  checks are mechanical, not proof of good translation. Re-read titles and
  card sentences in every added language before bundling.
