# 11. For Loop Counter on Serial Monitor

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Day_6.1_For Loops/Day_6.1_For Loops.ino` · Day 6.1 · Difficulty **1/5**

## What it does

Counts from 1 to 10 on the Serial Monitor using a `for` loop, then prints a blank line and repeats.

## What you learn

for loop, loop variable, Serial.println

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

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/02-analog-pwm-serial/day-6-1-for-loop-counter/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-6-1-for-loop-counter).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. No external hardware — just connect the board by USB and open Serial Monitor.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-6-1-for-loop-counter.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — prints 1…10 followed by an empty line each cycle.



## Polishing notes (changes from the original sketch)

- Added explanatory comments; no logic change.

