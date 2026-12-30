# 04. Clean Debounced Toggle Switch

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 1 — Digital I/O & Decisions
> Original source: `Day_24.1_Toggle_Switch/Day_24.1_Toggle_Switch.ino` · Day 24.1 · Difficulty **2/5**

## What it does

A refined toggle: waits 50 ms after the first press edge and re-reads the pin before flipping the LED state, rejecting switch bounce.

## What you learn

mechanical bounce, debounce, falling edge, state machine, boolean toggle

## Hardware required

- Arduino UNO (or compatible)
- Push button, LED, 220 Ω resistor

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `7` | Push button | Other side to GND (INPUT_PULLUP) |
| `2` | Red LED (anode via 220 Ω) | Cathode to GND |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/01-digital-io/day-24-1-debounced-toggle/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-24-1-debounced-toggle).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Button between pin 7 and GND; LED anode via 220 Ω to pin 2, cathode to GND.
2. Each clean press flips the LED ON or OFF exactly once.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-24-1-debounced-toggle.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload.

**Serial Monitor:** No Serial output.



## Polishing notes (changes from the original sketch)

- Re-read `butVal` after `delay(50)` — the original tested the stale pre-delay value, so the debounce check had no effect.
- Removed the 32-line commented-out draft ('My Own Version') that was left in the original file.
- Documented the falling-edge (`1 → 0`) detection and `oldVal` state memory.

