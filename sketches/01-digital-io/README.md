# Stage 1 — Digital I/O & Decisions

> Part of [Arduino Zero to Hero](../../README.md) · Difficulty **1–2** · Estimated **~4 h**
> Full course order and concept ladder: [ROADMAP.md](../../ROADMAP.md)

## What this stage teaches

Buttons, LEDs, pull-up/pull-down resistors, edge detection, switch debounce.

**Prerequisites:** No prior electronics needed. Start here.
**Milestone build:** Clean debounced toggle switch (`day-24-1-debounced-toggle`)

Every project folder below contains a `README.md` with the exact pin map, step-by-step hardware hookup, libraries, Serial Monitor usage and the fixes made to the original sketch — plus `wiring.svg` (schematic source), `wiring.png` (raster preview), `wiring.json` (netlist), the polished `.ino` code, and a live interactive page for the circuit.

Every project also has its own page — press the buttons, trace a net, drag a part —
at `https://qabellox.github.io/arduino-zero-to-hero/sketches/<stage>/<project>/`
(the **Schematic** column above), and all 71 sheets are collected on one page:
[schematics.html](https://qabellox.github.io/arduino-zero-to-hero/schematics.html).

## Projects in this stage (7)

| # | Project (wiring + explanation) | Schematic | Code | Original | Board | Difficulty |
|---|---|---|---|---|---|---|
| 01 | [Traffic Light with Three Push Buttons](day-1-traffic-buttons/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/01-digital-io/day-1-traffic-buttons/) | [day-1-traffic-buttons/day-1-traffic-buttons.ino](day-1-traffic-buttons/day-1-traffic-buttons.ino) | Day 1 | Arduino UNO (or compatible) | 1/5 |
| 02 | [Reading a Push Button over Serial](day-10-pushbutton-read/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/01-digital-io/day-10-pushbutton-read/) | [day-10-pushbutton-read/day-10-pushbutton-read.ino](day-10-pushbutton-read/day-10-pushbutton-read.ino) | Day 10 | Arduino UNO (or compatible) | 1/5 |
| 03 | [Push Button as a Toggle Switch (Edge Detection)](day-10-1-toggle-switch/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/01-digital-io/day-10-1-toggle-switch/) | [day-10-1-toggle-switch/day-10-1-toggle-switch.ino](day-10-1-toggle-switch/day-10-1-toggle-switch.ino) | Day 10.1 | Arduino UNO (or compatible) | 2/5 |
| 04 | [Clean Debounced Toggle Switch](day-24-1-debounced-toggle/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/01-digital-io/day-24-1-debounced-toggle/) | [day-24-1-debounced-toggle/day-24-1-debounced-toggle.ino](day-24-1-debounced-toggle/day-24-1-debounced-toggle.ino) | Day 24.1 | Arduino UNO (or compatible) | 2/5 |
| 05 | [Tilt Sensor LED Indicator](day-13-tilt-switch/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/01-digital-io/day-13-tilt-switch/) | [day-13-tilt-switch/day-13-tilt-switch.ino](day-13-tilt-switch/day-13-tilt-switch.ino) | Day 13 | Arduino UNO (or compatible) | 1/5 |
| 06 | [Button Without an External Resistor (INPUT_PULLUP)](push-buttons-no-resistor/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/01-digital-io/push-buttons-no-resistor/) | [push-buttons-no-resistor/push-buttons-no-resistor.ino](push-buttons-no-resistor/push-buttons-no-resistor.ino) | Standalone experiment | Arduino UNO (or compatible) | 1/5 |
| 07 | [Two-Button Dimmable LED with Buzzer Limits](day-10-3-two-buttons-dimmable-led/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/01-digital-io/day-10-3-two-buttons-dimmable-led/) | [day-10-3-two-buttons-dimmable-led/day-10-3-two-buttons-dimmable-led.ino](day-10-3-two-buttons-dimmable-led/day-10-3-two-buttons-dimmable-led.ino) | Day 10.3 | Arduino UNO (or compatible) | 2/5 |

## Common rules

- Never power motors, servos or LED strips from an Arduino I/O pin — use an external supply and tie all grounds together. See [WIRING_GUIDE.md](../../WIRING_GUIDE.md).
- Install libraries via **Tools → Manage Libraries…** (list in [LIBRARIES.md](../../LIBRARIES.md)); no third-party libraries are vendored.
- Never commit `secrets.h`; use `secrets.example.h` where present.
