#!/usr/bin/env python3
"""Render every `wiring.svg` to `wiring.png`, or verify that the PNGs are current.

Why both formats exist
----------------------
GitHub (and most Markdown viewers) do not reliably display an inline SVG image:
the file is proxied, served as text, and ends up as a broken image or a wall of
XML. A PNG previews everywhere — README, mobile app, issue comment, chat, a
lecture slide. The SVG stays in the repository as the vector source, linked from
the same paragraph.

Rasterising needs a renderer, and this repository is otherwise dependency-free,
so the raster step is deliberately optional and never runs in CI:

    npm install --no-save @resvg/resvg-js sharp      # once, anywhere
    python tools/rasterize_schematics.py --node /path/to/node

`--check` needs no Node at all: it reads the PNG header, compares the pixel
dimensions with the `width`/`height` of the SVG it was made from, and reports any
sheet whose picture no longer matches its drawing (which is what happens when a
netlist gains or loses a row).
"""
from __future__ import annotations

import argparse
import os
import shutil
import struct
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TARGET_WIDTH = 1240          # 1.19x the 1040 px drawing width: crisp on retina, still small
PALETTE_COLOURS = 64         # flat-colour line art: 64 colours are indistinguishable, 3x smaller

RENDER_JS = r"""
const fs = require('fs'), path = require('path');
const { Resvg } = require(process.argv[2] + '/@resvg/resvg-js');
const sharp = require(process.argv[2] + '/sharp');
const files = process.argv.slice(3);
(async () => {
  for (const f of files) {
    const svg = fs.readFileSync(f, 'utf8');
    const raw = new Resvg(svg, {
      fitTo: { mode: 'width', value: %(width)d },
      font: { loadSystemFonts: true },
      background: '#f7f9fc',
    }).render().asPng();
    const small = await sharp(raw)
      .png({ palette: true, colours: %(colours)d, effort: 10, compressionLevel: 9 })
      .toBuffer();
    fs.writeFileSync(path.join(path.dirname(f), 'wiring.png'), small);
  }
  console.log('rasterised ' + files.length + ' sheet(s)');
})();
""" % {"width": TARGET_WIDTH, "colours": PALETTE_COLOURS}


def sheets():
    """Every (folder, svg path, png path) in the repository, sorted."""
    out = []
    for dirpath, dirnames, filenames in os.walk(os.path.join(ROOT, "sketches")):
        dirnames.sort()
        if "wiring.svg" in filenames:
            out.append((dirpath,
                        os.path.join(dirpath, "wiring.svg"),
                        os.path.join(dirpath, "wiring.png")))
    return sorted(out)


def png_size(path):
    """(width, height) from the PNG IHDR, or None if this is not a complete PNG."""
    with open(path, "rb") as f:
        head = f.read(24)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return struct.unpack(">II", head[16:24])


def svg_size(path):
    import re
    with open(path, encoding="utf-8") as f:
        head = f.read(400)
    w = re.search(r'\bwidth="([\d.]+)"', head)
    h = re.search(r'\bheight="([\d.]+)"', head)
    if not (w and h):
        return None
    return float(w.group(1)), float(h.group(1))


def expected_png_size(svg_path):
    size = svg_size(svg_path)
    if not size:
        return None
    w, h = size
    return TARGET_WIDTH, round(h * TARGET_WIDTH / w)


def check():
    missing, stale, broken = [], [], []
    for folder, svg, png in sheets():
        rel = os.path.relpath(folder, ROOT)
        if not os.path.isfile(png):
            missing.append(rel)
            continue
        actual = png_size(png)
        if actual is None:
            broken.append(rel)
            continue
        want = expected_png_size(svg)
        if want and actual != want:
            stale.append((rel, actual, want))
    return missing, stale, broken


def render(node="node", modules=None):
    files = [svg for _, svg, _ in sheets()]
    script = os.path.join(ROOT, "build", "_rasterize.js")
    os.makedirs(os.path.dirname(script), exist_ok=True)
    with open(script, "w", encoding="utf-8") as f:
        f.write(RENDER_JS)
    try:
        subprocess.run([node, script, modules or os.getcwd(), *files], check=True)
    finally:
        os.remove(script)
        try:
            os.rmdir(os.path.dirname(script))
        except OSError:
            pass


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true",
                    help="verify the PNGs exist and match their SVG dimensions")
    ap.add_argument("--node", default=shutil.which("node") or "node",
                    help="node executable (default: whatever is on PATH)")
    ap.add_argument("--modules", default=None,
                    help="directory holding node_modules with @resvg/resvg-js and sharp")
    args = ap.parse_args(argv)

    if args.check:
        missing, stale, broken = check()
        if not (missing or stale or broken):
            print(f"schematics OK: {len(sheets())} PNG previews match their SVG dimensions")
            return 0
        for rel in missing:
            print(f"MISSING PNG: {rel}/wiring.png — run python tools/rasterize_schematics.py")
        for rel in broken:
            print(f"NOT A PNG: {rel}/wiring.png")
        for rel, actual, want in stale:
            print(f"OUT OF DATE: {rel}/wiring.png is {actual[0]}x{actual[1]}, "
                  f"the SVG needs {want[0]}x{want[1]}")
        print("PNG PREVIEWS OUT OF DATE")
        return 1

    if not shutil.which(args.node):
        print("node not found: install Node.js, or skip this step (the PNGs are committed)",
              file=sys.stderr)
        return 2
    render(args.node, args.modules)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
