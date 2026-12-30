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

![Wiring diagram for Reading a Photoresistor (LDR)](wiring.png)

> Vector source: [`wiring.svg`](wiring.svg) (identical sheet, scales without blurring) · Machine-readable pin/netlist data: [`wiring.json`](wiring.json) — usable to rebuild the circuit in free tools such as Wokwi, Tinkercad Circuits or Fritzing (see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

> Schematic not rendering? [Open the full schematic index](https://qabellox.github.io/arduino-zero-to-hero/schematics.html) — all 71 sheets drawn inline on one page.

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

