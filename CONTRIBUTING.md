# Contributing

This is both a portfolio and an open teaching resource. Contributions that improve
clarity, correctness or accessibility are welcome.

## Before you edit

1. Read [WIRING_GUIDE.md](WIRING_GUIDE.md) and [REPLICATION_AUDIT.md](REPLICATION_AUDIT.md).
   Do not re-introduce duplicate sketches or vendored third-party libraries.
2. Set up the dev environment (Python 3.11+, nothing else):

   ```bash
   python -m pip install -r requirements-dev.txt
   python -m pytest tests -q      # unit + integration tests
   python tools/qa.py --strict    # the full verification suite
   ```

3. **Generated files are generated.** `README.md`, `ROADMAP.md`,
   `REPLICATION_AUDIT.md`, `WIRING_GUIDE.md`, `LIBRARIES.md`, `HARDWARE.md`,
   `NOTICE.md`, every `sketches/<stage>/README.md`, every project `README.md`,
   `wiring.json`, `wiring.svg`, `docs/index.html` and each sketch's header comment
   come out of the generators described in [tools/README.md](tools/README.md).
   Change the **source** (a `tools/catalogs/stageN.py` entry or a generator), then
   regenerate:

   ```bash
   python tools/render_schematics.py       # wiring.svg sheets
   python tools/rasterize_schematics.py    # wiring.png previews (needs Node; see below)
   python tools/build_stage_indexes.py     # stage indexes
   python tools/build_docs.py              # root documents
   python tools/build_site.py              # docs/index.html
   ```

   The PNG step needs `npm install --no-save @resvg/resvg-js sharp`; every other
   step is plain Python. `python tools/rasterize_schematics.py --check` verifies the
   committed PNGs without Node, and CI runs it.

   Editing a generated file by hand is a CI failure — `qa.py` diffs every artefact
   against its generator.

4. Regenerating the *sketches themselves* needs the original sketchbook, which is
   not in this repository:

   ```bash
   ARDUINO_SOURCE=/path/to/sketchbook python tools/build_repo.py
   ARDUINO_SOURCE=/path/to/sketchbook python tools/build_docs.py --capture   # refresh the audit numbers
   ```

   Without it you can still fix a `.ino`, then hand-update the catalog entry, the
   `wiring.json` and the README pin table in the same commit (the QA suite will tell
   you the moment they disagree).

5. Never commit `secrets.h` or real WiFi credentials. Copy `secrets.example.h` →
   `secrets.h` locally; it is git-ignored. See [SECURITY.md](SECURITY.md).

6. Say which board you tested on, what you observed, and whether hardware
   verification was performed. "It compiles" and "I ran it on hardware" are
   different claims.

## How to change a pin or a wire

A pin lives in **six** places and they must agree:

| Place | Example |
|---|---|
| the sketch | `#define RED_PIN 11` |
| the catalog entry | `("11", "RGB red anode (via 220 Ω)", "Common cathode to GND")` in `tools/catalogs/stage2.py` |
| `wiring.json` | `{"pin": "11", "component": "RGB red anode (via 220 Ω)", …}` |
| the README pin table + step list | generated from the catalog |
| `wiring.svg` | generated from the JSON by `tools/schematic.py` |
| `wiring.png` | rasterised from that SVG by `tools/rasterize_schematics.py` |

Change the catalog, the sketch and the README prose, then run the generators. If you
only edit the JSON, `qa.py` reports
`freshness.catalog: wiring.json pins no longer match tools/catalogs`.

## Good first contributions

- Correct a wiring ambiguity, or add a clearer diagram note to a README.
- Add a translation of a README (Arabic/English are both used in this project).
- Report or fix a board-specific pin difference (UNO vs UNO R4 WiFi vs ESP32).
- Improve the workshop guide in [COMMUNITY_IMPACT.md](COMMUNITY_IMPACT.md).
- Add a symbol to `tools/schematic.py` for a component that falls back to the generic
  box, and a case to `tests/test_schematic.py`.

## Scope boundaries

- No third-party library dumps (install via Library Manager; see [LIBRARIES.md](LIBRARIES.md)).
- No binary blobs or generated build artefacts (`.hex`, `.elf`, `.o`).
- Preserve the six-stage curriculum ordering and the original project attribution in
  each sketch header.

## Commit and PR checklist

- [ ] `python -m pytest tests -q` passes
- [ ] `python tools/qa.py --strict` passes
- [ ] generators re-run, no `--check` failures
- [ ] new/changed behaviour described in the project README's *Polishing notes*
- [ ] hardware claim stated (compiled only, or tested on a physical board)
