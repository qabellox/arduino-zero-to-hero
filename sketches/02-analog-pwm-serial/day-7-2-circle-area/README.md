# 14. Circle Area Calculator over Serial

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Day_7.2_Area_of_Circle_on_Serial_Monitor/Day_7.2_Area_of_Circle_on_Serial_Monitor.ino` · Day 7.2 · Difficulty **1/5**

## What it does

Reads a radius from Serial Monitor and prints π × r² using float arithmetic.

## What you learn

Serial.parseFloat, float arithmetic, String messages

## Hardware required

- Arduino UNO (or compatible)
- USB cable only

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| — | — | No external electrical connections |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/02-analog-pwm-serial/day-7-2-circle-area/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-7-2-circle-area).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. No external hardware required.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-7-2-circle-area.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — enter a radius, read the computed area.

**Expected result:** 'The Area of Your Circle is ...' followed by a separator line.

## Polishing notes (changes from the original sketch)

- Fixed the typo 'Cirlce' → 'Circle' in the prompt string.
- Documented `String` literals and `parseFloat()`.

