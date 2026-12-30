# `tools/` — how this repository generates and verifies itself

Everything in this repo is **generated or checked** by the scripts here. All of them
are plain Python 3.11+ with no third-party dependencies, so they run anywhere — with
one documented exception: turning the schematics into PNG previews needs Node.js
(`tools/rasterize_schematics.py`), which is why that step is optional and never runs
in CI. The PNGs themselves are committed.

```
tools/
├── qa.py                    # the single verification entry point (CI runs this)
├── build_docs.py            # README / ROADMAP / audit / wiring & library docs
├── build_stage_indexes.py   # sketches/<stage>/README.md indexes
├── build_site.py            # docs/index.html (GitHub Pages)
├── schematic.py             # the schematic drawing engine (SVG)
├── render_schematics.py     # wiring.svg for every project, from wiring.json
├── rasterize_schematics.py  # wiring.png previews, rasterised from those SVGs
├── build_gallery.py         # docs/schematics.html: all 71 sheets inline, one page
├── wiring_diagram.py        # netlist writer + thin wrapper around schematic.py
├── build_repo.py            # full rebuild from the original sketchbook (needs the source tree)
├── common.py                # hashing / walking helpers
├── catalogs/                # the per-project source of truth (71 entries)
└── data/source_inventory.json  # frozen audit facts about the original sketchbook
```

## What runs without the original sketchbook

The original `D:\Esp32\Arduino` folder is **not** part of this repository, so most
tooling deliberately works from committed data only:

| Command | Needs the original sketchbook? | What it does |
|---|---|---|
| `python tools/qa.py --strict` | no | all verification rules (see below) |
| `python -m pytest tests -q` | no | unit + integration tests |
| `python tools/render_schematics.py` | no | rebuilds all 71 `wiring.svg` from `wiring.json` |
| `python tools/rasterize_schematics.py --check` | no | verifies the 71 `wiring.png` previews match their sheets |
| `python tools/rasterize_schematics.py` | Node.js + resvg/sharp | re-renders the PNG previews |
| `python tools/build_stage_indexes.py` | no | rebuilds the six stage indexes |
| `python tools/build_gallery.py` | no | rebuilds `docs/schematics.html` (all sheets inline) |
| `python tools/build_interactive.py` | no | rebuilds the 71 per-project pages in `docs/sketches/<stage>/<slug>/` |
| `python tools/build_site.py` | no | rebuilds the GitHub Pages site |
| `python tools/build_docs.py` | no | rebuilds the root documents from `manifest.json` + `tools/data/source_inventory.json` |
| `python tools/build_repo.py` | **yes** (`ARDUINO_SOURCE`) | regenerates the sketches themselves from the originals |

Every generator has a `--check` mode, and all of them are wired into CI, so a
committed file that no longer matches its generator fails the build:

```bash
python tools/render_schematics.py --check
python tools/rasterize_schematics.py --check
python tools/build_gallery.py --check
python tools/build_interactive.py --check
python tools/build_stage_indexes.py --check
python tools/build_site.py --check
python tools/build_docs.py --check
```

## The data flow

```
tools/catalogs/*.py        ← the only hand-maintained data (71 entries: pins, parts, fixes)
        │
        ├── build_repo.py ──────────► sketches/<stage>/<slug>/{*.ino, README.md, wiring.json}
        │                                    │
        │                                    ├── render_schematics.py ──► wiring.svg
        │                                    └── rasterize_schematics.py ► wiring.png
        │
        ├── manifest.json ──────────► build_docs.py ─► README.md, ROADMAP.md, REPLICATION_AUDIT.md, …
        │                          ─► build_stage_indexes.py ─► sketches/<stage>/README.md
        │                          ─► build_site.py ─► docs/index.html
        │
        └── tools/data/source_inventory.json ─► the audit numbers quoted in the docs
```

`qa.py` then cross-checks the result: a netlist may not disagree with its README,
its schematic, its catalog entry or the pins in the sketch.

## What `qa.py` verifies

`python tools/qa.py --list` prints the rule families. In short:

- **structure**: manifest schema, `folder == slug == sketch.ino`, every artefact present
  (`.ino`, `README.md`, `wiring.svg`, `wiring.png`, `wiring.json`), the PNG preview matches
  its SVG's dimensions, and every file a README promises actually exists
- **syntax**: balanced `{} () []` (comments and strings respected), `setup()`/`loop()`
  present, LF endings, final newline
- **metadata**: the generated `.ino` header, the README title, the difficulty badge and
  the stage index all agree with `manifest.json`
- **netlist**: `wiring.json` ⇄ README pin table ⇄ pins actually used in the sketch
  (resolved through `#define`s and library constructors such as `Stepper(...)`)
- **hardware**: `analogWrite()` on a pin with no PWM timer, `pulseIn()` without a
  timeout, unchecked `udp.read()`
- **secrets**: no credentials in the tree, no committed `secrets.h`, and every sketch
  that includes `secrets.h` must ship `secrets.example.h`
- **links**: every relative Markdown and image link resolves
- **freshness**: docs, site, stage indexes, schematics and catalog entries match their
  generators
- **docs**: the seven-section README skeleton in every project, no dangling
  fragments, every "N lines" claim in `SHOWCASE.md` matches the sketch, no image
  loaded from another host, and no document states a test count it cannot keep
  true
- **docs.tone**: no marketing vocabulary (a list of words that describe how a page
  feels rather than what the code does), and narrative prose may not lean on the
  em dash: the cap is one per 60 words, or one per 40 in the terse project READMEs
- **hygiene**: no vendored `libraries/`, no build artefacts

Exit codes: `0` clean, `1` errors (or warnings with `--strict`). Findings have three
severities — `error`, `warning` and `note`; notes never fail a build but are worth
reading (`--verbose`).

## Adding a project

1. Add an entry to the right `tools/catalogs/stageN.py` (pins, parts, wiring steps, fixes).
2. `ARDUINO_SOURCE=/path/to/sketchbook python tools/build_repo.py` — or, if you do not
   have the original, create the folder by hand following an existing sketch and add it
   to `manifest.json` with the same index rules.
3. `python tools/render_schematics.py && python tools/build_docs.py && python tools/build_stage_indexes.py && python tools/build_site.py`
4. `python tools/qa.py --strict` — fix everything it reports.
