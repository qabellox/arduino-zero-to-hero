# 27. Reading a Photoresistor (LDR)

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Day_9.6_Photoresistors/Day_9.6_Photoresistors.ino` · Day 9.6 · Difficulty **1/5**

## What it does

Prints the light-dependent voltage divider reading from A0 every 250 ms.

## What you learn

voltage divider, LDR, analogRead, serial logging

## Hardware required

- Arduino UNO (or compatible)
- Photoresistor (LDR), 10 kΩ resistor

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `A0` | LDR divider midpoint | 5 V → LDR → A0 → 10 kΩ → GND |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/02-analog-pwm-serial/day-9-6-photoresistor-read/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-9-6-photoresistor-read).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Build a voltage divider: 5 V to one leg of the LDR, the other leg to A0.
2. Connect a 10 kΩ resistor from A0 to GND. More light lowers LDR resistance, raising the reading.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-9-6-photoresistor-read.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — prints raw light level 0–1023 every 250 ms.



## Polishing notes (changes from the original sketch)

- Added a voltage-divider wiring diagram in comments; no logic change.

