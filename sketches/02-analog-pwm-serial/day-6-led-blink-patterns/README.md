# 10. For-Loop LED Blink Patterns

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Day_6_Loops/Day_6_Loops.ino` · Day 6 · Difficulty **1/5**

## What it does

Uses two `for` loops to blink a yellow LED 3 times, then a red LED 5 times, forever.

## What you learn

for loop, nested timing, digitalWrite, delay

## Hardware required

- Arduino UNO (or compatible)
- 2 LEDs (red, yellow), 2 × 220 Ω resistors

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `9` | Red LED (anode via 220 Ω) | Cathode to GND |
| `6` | Yellow LED (anode via 220 Ω) | Cathode to GND |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/02-analog-pwm-serial/day-6-led-blink-patterns/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-6-led-blink-patterns).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Connect each LED cathode to GND and its anode through a 220 Ω resistor to pin 9 (red) or pin 6 (yellow).
2. The sketch repeats 3 yellow blinks followed by 5 red blinks.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-6-led-blink-patterns.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload.

**Serial Monitor:** No Serial output.



## Polishing notes (changes from the original sketch)

- Added comments explaining the loop counters and blink cadence.

