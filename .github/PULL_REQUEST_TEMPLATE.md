## What changed

<!-- One paragraph. Link the affected sketch path(s), e.g. sketches/02-analog-pwm-serial/day-9-7-ldr-rgb-nightlight -->

## Why

<!-- Bug, doc gap, safety issue, new symbol in the schematic engine, … -->

## Verification

- [ ] `python -m pytest tests -q` passes
- [ ] `python tools/qa.py --strict` passes
- [ ] generators re-run (`render_schematics`, `build_stage_indexes`, `build_docs`, `build_site`)
- [ ] generated files were **not** edited by hand

## Hardware claim

<!-- Pick one. This repository's credibility rests on being precise about this. -->

- [ ] Compiles only (`arduino-cli compile --fqbn …`), not run on hardware
- [ ] Tested on real hardware — board: __________, what I observed: __________
- [ ] Documentation only, no behaviour change

## Safety check (wiring changes only)

- [ ] No motor/servo/strip powered from an I/O pin
- [ ] Common ground documented
- [ ] PWM pins are actually PWM-capable on the target board (UNO/R4: D3, D5, D6, D9, D10, D11)
