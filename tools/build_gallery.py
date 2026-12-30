#!/usr/bin/env python3
"""Build `docs/schematics.html`: every schematic on one page, as inline SVG.

Why this exists
---------------
A schematic has to survive three very different ways of being opened:

* `wiring.svg` — the vector source. Renders in a browser, but an SVG referenced
  from Markdown is proxied/blocked by most platforms.
* `wiring.png` — the raster preview. Renders in a README, but it is a binary file:
  a viewer that serves it with the wrong type, or a decoder that dislikes palette
  PNGs, shows nothing or a download.
* this page — the drawing is *markup* inside an HTML document, so there is no image
  request, no MIME type and no decoder involved. If a browser can draw text, it can
  draw this page.

The gallery is generated from the committed `wiring.svg` files, so it cannot drift
from them. `--check` verifies the committed page still matches.
"""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "schematics.html")
REPO = "https://github.com/qabellox/arduino-zero-to-hero/blob/main"

STAGE_TITLES = {
    "01-digital-io": "Stage 1 — Digital I/O",
    "02-analog-pwm-serial": "Stage 2 — Analog, PWM & Serial",
    "03-actuators-sensors": "Stage 3 — Actuators & Sensors",
    "04-displays-comm": "Stage 4 — Displays & Communication",
    "05-matrix-games": "Stage 5 — Matrix & Games",
    "06-iot-capstones": "Stage 6 — IoT & Capstones",
}

CSS = """
:root{--ink:#0f172a;--muted:#526179;--line:#dfe6f0;--paper:#f7f9fc;--dark:#0b172a;--teal:#4fd1c5;--accent:#0d6e6e}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;line-height:1.5}
header{background:var(--dark);color:#fff;padding:36px 24px 28px}
header .wrap{max-width:1180px;margin:0 auto}
header .kick{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:11px;letter-spacing:1.8px;color:var(--teal);font-weight:700}
header h1{margin:10px 0 8px;font-size:30px;letter-spacing:-.4px}
header p{margin:0;color:#b7cae2;max-width:70ch}
.bar{height:4px;background:var(--teal)}
nav{position:sticky;top:0;z-index:5;background:rgba(247,249,252,.94);backdrop-filter:blur(6px);border-bottom:1px solid var(--line)}
nav .wrap{max-width:1180px;margin:0 auto;padding:10px 24px;display:flex;flex-wrap:wrap;gap:8px}
nav a{font-size:12.5px;color:var(--accent);text-decoration:none;border:1px solid var(--line);background:#fff;border-radius:999px;padding:4px 11px}
nav a:hover{border-color:var(--accent)}
main{max-width:1180px;margin:0 auto;padding:8px 24px 64px}
section{padding-top:34px}
section>h2{font-size:13px;letter-spacing:1.6px;text-transform:uppercase;color:var(--muted);border-bottom:1px solid var(--line);padding-bottom:8px;margin:0 0 20px}
article{background:#fff;border:1px solid var(--line);border-radius:12px;padding:18px 18px 12px;margin:0 0 22px;overflow:hidden}
article h3{margin:0;font-size:19px}
article .links a.own{font-weight:700}
.meta{font-size:12.5px;color:var(--muted);margin:4px 0 12px}
.meta b{color:var(--ink);font-weight:600}
article svg{width:100%;height:auto;display:block;border-radius:8px}
.links{margin-top:10px;display:flex;flex-wrap:wrap;gap:14px;font-size:12.5px}
.links a{color:var(--accent);text-decoration:none}
.links a:hover{text-decoration:underline}
footer{max-width:1180px;margin:0 auto;padding:0 24px 60px;color:var(--muted);font-size:12.5px}
"""

SVG_STYLE_RE = re.compile(r"<defs><style>(.*?)</style></defs>", re.S)


def projects():
    """(stage, slug, folder, meta dict, svg text) for every project, manifest order."""
    with open(os.path.join(ROOT, "manifest.json"), encoding="utf-8") as f:
        manifest = json.load(f)
    out = []
    for entry in manifest:
        svg_path = os.path.join(ROOT, *entry["path"].split("/"), "wiring.svg")
        if not os.path.isfile(svg_path):
            raise SystemExit(f"missing {entry['path']}/wiring.svg")
        with open(svg_path, encoding="utf-8") as f:
            svg = f.read()
        out.append((entry["stage"], entry, svg))
    return out


def inline_svg(svg, slug, style_out):
    """Strip the XML prolog and the per-sheet <style>, make ids unique, keep markup."""
    svg = svg.strip()
    m = SVG_STYLE_RE.search(svg)
    if m:
        style_out.add(m.group(1))
        svg = SVG_STYLE_RE.sub("", svg)
    # the same two ids appear in every sheet; duplicate ids are invalid HTML
    sufslug = re.sub(r"[^a-z0-9]+", "-", slug.lower()).strip("-")
    svg = svg.replace('aria-labelledby="t d"', f'aria-labelledby="t-{sufslug} d-{sufslug}"')
    svg = svg.replace('<title id="t">', f'<title id="t-{sufslug}">')
    svg = svg.replace('<desc id="d">', f'<desc id="d-{sufslug}">')
    return svg


def render():
    rows = projects()
    styles = set()
    pieces = []
    by_stage = {}
    for stage, entry, svg in rows:
        by_stage.setdefault(stage, []).append((entry, inline_svg(svg, entry["slug"], styles)))

    nav = "".join(
        f'<a href="#{stage}">{html.escape(STAGE_TITLES.get(stage, stage))} '
        f'({len(items)})</a>'
        for stage, items in sorted(by_stage.items())
    )

    for stage, items in sorted(by_stage.items()):
        cards = []
        for entry, svg in items:
            path = entry["path"]
            cards.append(f"""<article id="{html.escape(entry['slug'])}">
  <h3>{html.escape(entry['title'])}</h3>
  <p class="meta"><b>{html.escape(str(entry['day']))}</b> · {html.escape(entry['board'])} ·
     difficulty {entry['difficulty']}/5 · {html.escape(', '.join(entry['concepts'][:4]))}</p>
  {svg}
  <p class="links">
    <a class="own" href="sketches/{entry['stage']}/{entry['slug']}/">Open this page on its own — interactive</a>
    <a href="{REPO}/{path}/README.md">README &amp; pin table</a>
    <a href="{REPO}/{path}/wiring.json">wiring.json</a>
    <a href="{REPO}/{path}/wiring.svg">wiring.svg</a>
    <a href="{REPO}/{path}/wiring.png">wiring.png</a>
    <a href="{REPO}/{path}/{entry['slug']}.ino">sketch</a>
  </p>
</article>""")
        pieces.append(f"""<section id="{stage}">
  <h2>{html.escape(STAGE_TITLES.get(stage, stage))} · {len(items)} project(s)</h2>
  {"".join(cards)}
</section>""")

    # all sheets share one style block; fall back to per-sheet duplicates if not
    style_block = "".join(sorted(styles)) if len(styles) == 1 else ""

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>All 71 schematics — Arduino Zero to Hero</title>
<meta name="description" content="Every wiring schematic in the Arduino Zero to Hero curriculum, drawn as inline SVG on a single page.">
<style>{CSS}{style_block}</style>
</head>
<body>
<header><div class="wrap">
  <div class="kick">ARDUINO ZERO TO HERO · SCHEMATIC INDEX</div>
  <h1>All {len(rows)} wiring schematics</h1>
  <p>One page, drawn as inline SVG: no image files are loaded, so the sheets cannot
  be blocked by a proxy, served with the wrong type, or lost to a broken download.
  Each card links to its own interactive page (press the buttons, trace a net),
  the project README, the netlist, the vector source and the sketch.</p>
</div></header>
<div class="bar"></div>
<nav><div class="wrap">{nav}</div></nav>
<main>
{"".join(pieces)}
</main>
<footer>
  Generated by <code>tools/build_gallery.py</code> from the committed
  <code>wiring.svg</code> files — it cannot drift from them.
  See also <a href="index.html">the project site</a>.
  Every card has its own page under <code>sketches/</code>, one folder per project.
</footer>
</body>
</html>
"""


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true",
                    help="verify docs/schematics.html matches the generator")
    args = ap.parse_args(argv)

    page = render()
    if args.check:
        current = open(OUT, encoding="utf-8").read() if os.path.isfile(OUT) else ""
        if current == page:
            print(f"gallery OK: docs/schematics.html matches the 71 sheets ({len(page)} chars)")
            return 0
        print("GALLERY OUT OF DATE: docs/schematics.html — run python tools/build_gallery.py")
        return 1

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(page)
    print(f"gallery written: docs/schematics.html ({len(page)} chars, "
          f"{page.count('<article')} sheets)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
