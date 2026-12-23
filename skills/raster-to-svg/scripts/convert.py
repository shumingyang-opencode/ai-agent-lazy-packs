#!/usr/bin/env python3
"""Batch-convert raster images (JPG/PNG/WebP/...) to SVG via vtracer.

Examples:
    convert.py logo.jpg
    convert.py logo.jpg icon.png -o out/ --preset poster --transparent-bg
    convert.py scans/ --preset bw --adaptive --recursive -o svg-out/
"""

import argparse
import io
import sys
from pathlib import Path
from xml.etree import ElementTree

import vtracer
from PIL import Image, ImageChops

SUPPORTED_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".bmp", ".tif", ".tiff"}


def parse_hex_color(text):
    text = text.strip().lstrip("#")
    if len(text) != 6:
        raise ValueError(f"invalid hex color: {text!r} (expected like #ffffff)")
    return tuple(int(text[i : i + 2], 16) for i in (0, 2, 4))


def detect_bg_color(rgb):
    """Average the four corner patches; logos/icons usually sit on a solid bg."""
    w, h = rgb.size
    s = max(1, min(10, w // 20 or 1, h // 20 or 1))
    corners = [(0, 0), (w - s, 0), (0, h - s), (w - s, h - s)]
    totals = [0, 0, 0]
    count = 0
    for x, y in corners:
        raw = rgb.crop((x, y, x + s, y + s)).tobytes()  # RGB, 3 bytes per pixel
        for i in range(0, len(raw), 3):
            totals[0] += raw[i]
            totals[1] += raw[i + 1]
            totals[2] += raw[i + 2]
            count += 1
    return tuple(int(t / count) for t in totals)


def apply_transparency(data, tolerance, bg_color_hex):
    """Make near-solid-background pixels transparent; return new PNG bytes."""
    img = Image.open(io.BytesIO(data))
    img.load()
    has_alpha = img.mode in ("RGBA", "LA", "PA") or "transparency" in img.info
    if has_alpha:
        # Respect existing transparency; still return decoded PNG bytes.
        out = io.BytesIO()
        img.convert("RGBA").save(out, format="PNG")
        return out.getvalue()

    rgb = img.convert("RGB")
    bg = parse_hex_color(bg_color_hex) if bg_color_hex else detect_bg_color(rgb)
    solid = Image.new("RGB", rgb.size, bg)
    diff = ImageChops.difference(rgb, solid)
    r, g, b = diff.split()
    max_diff = ImageChops.lighter(ImageChops.lighter(r, g), b)
    bg_mask = max_diff.point(lambda v: 255 if v <= tolerance else 0)

    rgba = rgb.convert("RGBA")
    alpha = rgba.getchannel("A")
    alpha = ImageChops.darker(alpha, ImageChops.invert(bg_mask))
    rgba.putalpha(alpha)
    out = io.BytesIO()
    rgba.save(out, format="PNG")
    return out.getvalue()


def load_palette(args):
    colors = []
    if args.palette:
        colors.extend(p.strip() for p in args.palette.split(",") if p.strip())
    if args.palette_file:
        text = Path(args.palette_file).read_text(encoding="utf-8")
        colors.extend(p.strip() for p in text.replace(",", "\n").splitlines() if p.strip())
    normalized = []
    for c in colors:
        normalized.append(c if c.startswith("#") else f"#{c}")
    return normalized


def build_config(args):
    if args.preset == "poster":
        cfg = vtracer.Config.poster()
        if args.mode is None:
            cfg.mode = "polygon"  # crisp edges for flat logos/icons
    elif args.preset == "bw":
        cfg = vtracer.Config.bw()
    elif args.preset == "photo":
        cfg = vtracer.Config.photo()
    else:
        cfg = vtracer.Config()

    overrides = {
        "mode": args.mode,
        "clustering": args.clustering,
        "hierarchical": args.hierarchical,
        "filter_speckle": args.filter_speckle,
        "color_precision": args.color_precision,
        "layer_difference": args.gradient_step,
        "corner_threshold": args.corner_threshold,
        "length_threshold": args.length_threshold,
        "splice_threshold": args.splice_threshold,
        "simplify": args.simplify,
        "path_precision": args.path_precision,
        "max_colors": args.max_colors,
        "optimize": args.optimize,
        "binary_threshold": args.threshold,
        "adaptive_window": args.adaptive_window,
        "adaptive_t": args.adaptive_t,
        "watershed_detail": args.watershed_detail,
    }
    for attr, value in overrides.items():
        if value is not None:
            setattr(cfg, attr, value)
    if args.adaptive or (args.adaptive_window or 0) > 0:
        cfg.adaptive = True
    palette = load_palette(args)
    if palette:
        cfg.palette = palette
    return cfg


def collect_jobs(inputs, recursive, out_dir_arg):
    """Return list of (src, out) jobs. Never overwrites inputs."""
    entries = []  # (src, dir_root or None)
    for raw in inputs:
        p = Path(raw)
        if not p.exists():
            print(f"WARN missing input skipped: {p}", file=sys.stderr)
            continue
        if p.is_file():
            if p.suffix.lower() in SUPPORTED_EXTS:
                entries.append((p, None))
            else:
                print(f"WARN unsupported file skipped: {p}", file=sys.stderr)
        else:
            found = []
            iterator = p.rglob("*") if recursive else p.glob("*")
            for f in sorted(iterator):
                if f.is_file() and f.suffix.lower() in SUPPORTED_EXTS:
                    found.append(f)
            if not found:
                print(f"WARN no supported images in: {p}", file=sys.stderr)
            entries.extend((f, p) for f in found)

    jobs = []
    used_outputs = set()
    multi = len(entries) > 1
    for src, root in entries:
        if out_dir_arg:
            out_dir = Path(out_dir_arg)
            if root is not None and recursive:
                out = out_dir / src.relative_to(root).with_suffix(".svg")
            else:
                out = out_dir / (src.stem + ".svg")
        elif root is not None:
            out_dir = root / "svg"
            if recursive:
                out = out_dir / src.relative_to(root).with_suffix(".svg")
            else:
                out = out_dir / (src.stem + ".svg")
        elif multi:
            out = src.parent / "svg" / (src.stem + ".svg")
        else:
            out = src.with_suffix(".svg")

        # De-duplicate outputs within this run (flat output, same stem).
        candidate, n = out, 2
        while candidate in used_outputs:
            candidate = out.with_name(f"{out.stem}_{n}.svg")
            n += 1
        used_outputs.add(candidate)
        jobs.append((src, candidate))
    return jobs


def convert_one(src, out, args):
    cfg = build_config(args)
    data = src.read_bytes()
    if args.transparent_bg:
        data = apply_transparency(data, args.bg_tolerance, args.bg_color)
    svg = cfg.convert_bytes(data)
    ElementTree.fromstring(svg)  # raises on invalid XML
    if "<image" in svg.lower():
        raise RuntimeError("output embeds a raster <image>; refusing to write")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(svg, encoding="utf-8")
    return svg.count("<path"), out.stat().st_size


def main(argv=None):
    parser = argparse.ArgumentParser(description="Convert raster images to SVG with vtracer.")
    parser.add_argument("inputs", nargs="+", help="image file(s) or directory/directories")
    parser.add_argument("-o", "--out-dir", default=None, help="output directory (default: alongside input, or <dir>/svg)")
    parser.add_argument("--preset", choices=["poster", "bw", "photo", "default"], default="poster")
    parser.add_argument("--mode", choices=["pixel", "polygon", "spline"], default=None)
    parser.add_argument("--clustering", choices=["color-cluster", "bw", "watershed"], default=None)
    parser.add_argument("--hierarchical", choices=["stacked", "cutout"], default=None)
    parser.add_argument("--max-colors", type=int, default=None, help="auto-quantize palette to at most N colors")
    parser.add_argument("--palette", default=None, help="comma-separated hex colors, e.g. #112233,#445566")
    parser.add_argument("--palette-file", default=None, help="file with hex colors, comma/newline separated")
    parser.add_argument("-f", "--filter-speckle", type=int, default=None, help="discard patches smaller than N px (denoise)")
    parser.add_argument("-p", "--color-precision", type=int, default=None, help="significant bits per channel, 1..8")
    parser.add_argument("-g", "--gradient-step", type=int, default=None, help="color difference between gradient layers, 0..255")
    parser.add_argument("--simplify", type=float, default=None, help="curve simplification tolerance in px (try 1-2.5)")
    parser.add_argument("--path-precision", type=int, default=None, help="decimal places in output coordinates")
    parser.add_argument("--corner-threshold", type=int, default=None)
    parser.add_argument("--length-threshold", type=float, default=None)
    parser.add_argument("--splice-threshold", type=int, default=None)
    parser.add_argument("--optimize", type=int, default=None, help="0=off, 1=quantize+cleanup, 2=+shorthands")
    parser.add_argument("--threshold", type=int, default=None, help="bw: binary threshold 0..255 (foreground below it)")
    parser.add_argument("--adaptive", action="store_true", help="bw: adaptive threshold for uneven lighting")
    parser.add_argument("--adaptive-window", type=int, default=None, help="bw adaptive window px (implies --adaptive)")
    parser.add_argument("--adaptive-t", type=float, default=None, help="bw adaptive sensitivity %% below local mean")
    parser.add_argument("--watershed-detail", type=int, default=None, help="watershed cut level, higher = more regions")
    parser.add_argument("--transparent-bg", action="store_true", help="make near-solid background transparent (best for logos on white/solid bg)")
    parser.add_argument("--bg-color", default=None, help="background color hex, e.g. #ffffff (default: corner average)")
    parser.add_argument("--bg-tolerance", type=int, default=16, help="color distance <= tolerance counts as background (default 16)")
    parser.add_argument("--recursive", action="store_true", help="descend into subdirectories when input is a directory")
    parser.add_argument("--force", action="store_true", help="overwrite existing .svg outputs")
    args = parser.parse_args(argv)

    jobs = collect_jobs(args.inputs, args.recursive, args.out_dir)
    if not jobs:
        print("ERROR no supported images found", file=sys.stderr)
        return 2

    ok = skipped = failed = 0
    for src, out in jobs:
        if out.exists() and not args.force:
            print(f"SKIP exists (use --force): {src} -> {out}")
            skipped += 1
            continue
        try:
            paths, size = convert_one(src, out, args)
        except Exception as exc:  # noqa: BLE001 - report per-file and continue batch
            print(f"FAIL {src}: {exc}", file=sys.stderr)
            failed += 1
            continue
        print(f"OK {src} -> {out} ({paths} paths, {size / 1024:.1f} KB)")
        ok += 1

    print(f"done: {ok} converted, {skipped} skipped, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
