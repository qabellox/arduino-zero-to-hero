# 05. Tilt Sensor LED Indicator

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 1 — Digital I/O & Decisions
> Original source: `Day_13_Tilt_Switches_/Day_13_Tilt_Switches_.ino` · Day 13 · Difficulty **1/5**

## What it does

Reads a tilt switch on pin 2 and lights a blue LED when tilted (LOW) or a red LED when level (HIGH).

## What you learn

digital input, INPUT_PULLUP, binary state, conditional output

## Hardware required

- Arduino UNO (or compatible)
- Tilt / mercury-free ball switch, 2 LEDs, 2 × 220 Ω resistors

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `2` | Tilt switch | Other side to GND (INPUT_PULLUP) |
| `3` | Red LED (anode via 220 Ω) | Cathode to GND — level state |
| `4` | Blue LED (anode via 220 Ω) | Cathode to GND — tilted state |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/01-digital-io/day-13-tilt-switch/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-13-tilt-switch).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Connect one leg of the tilt switch to pin 2 and the other to GND.
2. Connect red LED anode via 220 Ω to pin 3, blue LED anode via 220 Ω to pin 4, both cathodes to GND.
3. Tilt the board: the printed `0`/`1` at 9600 baud changes and the active LED swaps.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-13-tilt-switch.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — prints `0` when tilted (LOW) and `1` when level (HIGH), every 100 ms.



## Polishing notes (changes from the original sketch)

- Added header and section comments; no logic change required.

