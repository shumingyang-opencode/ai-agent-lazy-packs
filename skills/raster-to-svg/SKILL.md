---
name: raster-to-svg
description: |
  Convert raster images (JPG/JPEG/PNG/WebP) into SVG vector graphics by automatic tracing with vtracer.
  Use for logos, icons, wordmarks, flat illustrations, diagrams, and batch conversion of a folder of images.
  Triggers: "轉 SVG", "轉成向量圖", "圖檔轉SVG", "logo 轉 SVG", "JPG 轉 SVG", "PNG 轉 SVG",
  "raster to vector", "trace image to SVG", "vectorize this image", "批次轉 SVG".
  Do NOT use for photo-realistic vectorization (tracing a photo yields huge noisy SVG)
  or OCR/editable-text recovery (logo text becomes outlines). Hand reconstruction is an
  opt-in route inside this skill (Workflow steps 2 and 4) — never claim it recovers the
  original authoring geometry pixel-for-pixel.
---

# raster-to-svg — Raster to SVG: traced or hand-reconstructed (ask first)

Two routes: automatic tracing with [vtracer](https://github.com/visioncortex/vtracer) 1.0.0
(MIT/Apache-2.0, Rust core, Python wheel), or hand-reconstructed SVG authored from measured
geometry and gradients. **Always confirm the route with the user before converting**
(Workflow step 2), unless they already stated their preference in the request.

Resolve `<skill-dir>` to the directory containing this `SKILL.md`.

## Runtime

Bundled venv (created at install time). If it is missing, recreate it:

```powershell
# Windows PowerShell
uv venv "<skill-dir>\.venv" --python 3.12
uv pip install --python "<skill-dir>\.venv\Scripts\python.exe" -r "<skill-dir>\requirements.txt"
```

```bash
# macOS / Linux
uv venv "<skill-dir>/.venv" --python 3.12
uv pip install --python "<skill-dir>/.venv/bin/python" -r "<skill-dir>/requirements.txt"
```

Python entry points used below:

- Windows: `<skill-dir>\.venv\Scripts\python.exe`
- macOS/Linux: `<skill-dir>/.venv/bin/python`

## Workflow

1. **Inspect the input.** View the image. Note: file type, size, whether it is a
   flat logo/icon on a solid background, black-and-white line art, or a photo.
   Also judge whether the shading is flat fills or smooth gradients/gloss —
   that decides between normal tracing and the warn-first path in the table below.
   Prefer a PNG/high-resolution original over a small low-quality JPEG when available:
   vtracer follows pixel edges, so JPEG artifacts become extra paths/colors.
2. **Confirm the route with the user (interactive checkpoint — do not skip silently).**
   Summarize what you found in one or two sentences (image type; flat vs gradient/gloss;
   has transparency or solid background; approximate quality/size), then ask — using the
   question tool when available (max 3 questions, recommended option first), otherwise ask
   in chat and **wait for the answer** before converting. Skip asking only if the user already
   stated the preference in their request (e.g. "快速轉就行" / "要正式版，手寫重建") or a batch
   policy was already agreed. Ask only what is genuinely ambiguous:
   - **Route (always ask unless already stated):**
     - *Quick trace (vtracer)* — recommended for flat logos/icons, B/W line art, and batches.
       Seconds, automatic; gradients become flat color bands.
     - *Hand reconstruction* — recommended for a single gradient/glossy logo meant as a final
       asset. Slower; the agent measures geometry and authors shapes/gradients manually.
       Tiny, smooth, editable; still an approximation, not the recovered original source.
     - *Both — compare* — traced draft plus reconstruction, then pick after visual comparison.
   - **Background:** transparent (recommended for logos/icons) vs keep the original background.
     Only ask when the source is opaque and the intent is unclear; if the PNG already has
     alpha, keep it and do not ask.
   - **Fidelity vs size (trace route only, only when the tradeoff is material):** faithful
     defaults vs simplified smaller output (`--max-colors` / `--simplify`).
   For a folder/batch, ask once for the whole batch and apply that policy to every file —
   never ask per file. Record the answers; they override the defaults below.
3. **Pick a preset (trace route).** If the route is hand reconstruction or both, skip this
   table for the reconstruction part and use the reconstruction sub-steps in step 4.

   | Image type | Preset | Extra flags |
   |---|---|---|
   | Color logo / icon / flat illustration | `poster` (script default; mode forced to `polygon`) | `--transparent-bg` if background is solid. For a **JPEG logo with few apparent colors**, start with `--max-colors <approx. count, or 12-16 if unknown> --simplify 1.5 --filter-speckle 8` — measured on a synthetic 5-color JPEG logo (800x400, white bg): poster defaults gave 146 paths/~140 fills/11.6 KB, the tuned flags gave 31 paths/6 fills/4.9 KB. Do not cap colors this way for gradient-rich artwork. |
   | Gradient/glossy logo (smooth shading, thousands of colors, e.g. metallic sphere + gradient letter) | `poster` with `--mode spline --simplify 1.5` (do NOT cap `--max-colors`; do NOT use polygon) | **Warn the user first.** Tracing bands gradients into flat color strips and the file may exceed the source PNG. Measured on a real 182x180 gradient logo: polygon default = 145 paths/12.3 KB but faceted; spline+simplify = 145 paths/25.8 KB smoother but still banded; `photo` preset = 31 paths/8.6 KB but distorted shapes. For a final brand asset, recommend a hand-reconstructed SVG (author the gradients/shapes directly) over any traced output; deliver the traced file only as an approximation/draft. |
   | B/W line art / scan / signature | `bw` | `--adaptive` for uneven lighting or photos of paper; `--threshold 128` default |
   | Photo / detailed illustration | `photo` | expect a large file; add `--simplify 1.5-2.5` and `--max-colors` to bound size; warn the user first |
   | Pixel art | any preset | `--mode pixel` |

4. **Execute the chosen route.**
   - *Trace route:* run the batch script. Output defaults: single file → sibling `.svg`;
     directory input → `<dir>/svg/`; never overwrites source images, existing
     outputs are skipped unless `--force`.

   ```powershell
   # Windows — single transparent-background logo
   & "<skill-dir>\.venv\Scripts\python.exe" "<skill-dir>\scripts\convert.py" logo.jpg --transparent-bg

   # Windows — whole folder, tuned for noisy JPEG logos
   & "<skill-dir>\.venv\Scripts\python.exe" "<skill-dir>\scripts\convert.py" images\ -o svg\ --transparent-bg --max-colors 16 --filter-speckle 8 --simplify 1.5
   ```

   ```bash
   # macOS/Linux equivalents
   "<skill-dir>/.venv/bin/python" "<skill-dir>/scripts/convert.py" logo.jpg --transparent-bg
   ```

   - *Reconstruction route (hand-authored; vtracer not used):*
     1. **Measure.** Enlarge and view the image. With a small Pillow analysis script (in a
        temp work dir, not the skill dir) get canvas size, opaque/alpha bbox, color-region
        bboxes (e.g. blue vs gray pixels), and row/column runs for key shapes (stems,
        counters/holes, cutouts, segment boundaries).
     2. **Author.** Write the SVG as a text file: `viewBox` = source pixel canvas;
        primitives/paths plus gradients, clips, and masks for shading and cutouts;
        transparent canvas unless the user chose to keep the background. No embedded
        raster (`<image>`, data URLs, `foreignObject`) — real vector geometry only.
        Name it `<stem>-reconstructed.svg` in the agreed output directory.
     3. **Render-compare and iterate.** Screenshot the result with any available renderer
        (headless browser/Edge/Playwright) and view it beside the enlarged original.
        Do at least one refinement pass on geometry/shading mismatches before presenting.
        Report honestly what is approximated (e.g. swoosh curvature, gloss highlights);
        never claim the original vector source was recovered.
   - *Both route:* run both sub-routes, keep outputs distinct (`<stem>.svg` traced,
     `<stem>-reconstructed.svg` hand-authored), and present the comparison in step 6.

5. **Tune only from evidence (trace route).** If the output has thousands of paths or stray
   colors (noisy JPEG), re-run with larger `--filter-speckle`, lower
   `--color-precision`, `--max-colors N` or `--palette '#aabbcc,#112233'`,
   and `--simplify 1-2.5`. If curves look polygonal, switch `--mode spline`.
   If the user will edit the SVG in an editor, `--hierarchical cutout` gives
   seam-free non-overlapping regions (larger file) instead of stacked layers.
6. **Verify, report, and confirm with the user.** Traced outputs are XML-validated by the
   script (which also rejects embedded raster `<image>` elements) and reported with per-file
   path count + size; validate reconstructed SVG XML by parsing it the same way before reporting.
   Report those numbers to the user, state skipped/failed files, and disclose
   limits: text is traced as outlines (not editable text), `--transparent-bg`
   only works for near-solid backgrounds (disable for gradients/textures),
   and photo tracing is inherently lossy/noisy.
   For gradient/photo-like inputs, also render-compare the SVG visually
   (browser or any available SVG renderer) before calling it done — path
   counts alone do not reveal banding or distorted counters/holes.
   Then close the loop interactively: present the output path(s), the key numbers
   (paths/size for traced; element/gradient summary for reconstructed), and the visual
   comparison when available. Ask the user — accept as-is, tune parameters and re-run,
   switch route (trace ↔ reconstruction), or make the other route to compare — and wait
   for the answer. Do not silently stop at a mediocre first pass, and do not silently
   over-iterate: one extra iteration for a clear visible defect is fine, then check back.

## Key vtracer 1.0.0 notes

- API is `vtracer.Config(...)` / `cfg.convert_bytes(data)` / `vtracer.convert_file(in, out)`.
  The old 0.6.x `convert_image_to_svg_py(..., colormode=...)` API no longer exists.
- Presets differ only slightly: `poster` = default with `color_precision=8`;
  `bw` = `clustering="bw"`; `photo` = `filter_speckle=10`, `layer_difference=48`,
  `corner_threshold=180`. The full flag list is in `convert.py --help`.
- `--transparent-bg` preprocessing (Pillow): detects background from corner
  average (or `--bg-color`), makes pixels within `--bg-tolerance` (default 16,
  per-channel max difference) transparent, then traces the PNG. Antialiased
  edges may keep a faint halo; raise tolerance slightly if needed.
