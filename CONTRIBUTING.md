# Contributing

This is both a portfolio and an open teaching resource. Contributions that improve clarity, correctness or accessibility are welcome.

## Before you edit

1. Read [WIRING_GUIDE.md](WIRING_GUIDE.md) and [REPLICATION_AUDIT.md](REPLICATION_AUDIT.md). Do not re-introduce duplicate sketches or vendored third-party libraries.
2. Run the QA suite: `python tools/qa.py`. It checks all 71 sketches for balanced syntax, valid links, no committed secrets and no vendored `libraries/` folder.
3. If you change a sketch's pin assignments or behaviour, update that sketch's `README.md` pin map and step-by-step wiring in the same commit — the README is generated from `tools/catalogs/stage*.py`, so update the catalog and regenerate with:
   `$env:ARDUINO_SOURCE='<path-to-source-sketchbook>'; python tools/build_repo.py; python tools/build_docs.py; python tools/build_site.py`
4. Never commit `secrets.h` or real WiFi credentials. Copy `secrets.example.h` → `secrets.h` locally; it is git-ignored.
5. State which board you tested on, what you observed, and whether hardware verification was performed. "It compiles" and "I ran it on hardware" are different claims.

## Good first contributions

- Correct a wiring ambiguity or add a clearer component photo/diagram reference to a README.
- Add a translation of a README (Arabic/English are both used in this project).
- Report or fix a board-specific pin difference (UNO vs UNO R4 WiFi vs ESP32).
- Improve the workshop guide in [COMMUNITY_IMPACT.md](COMMUNITY_IMPACT.md).

## Scope boundaries

- No third-party library dumps (install via Library Manager; see [LIBRARIES.md](LIBRARIES.md)).
- No binary blobs or generated build artefacts (`.hex`, `.elf`, `.o`).
- Preserve the six-stage curriculum ordering and the original project attribution in each sketch header.
