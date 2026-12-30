# 24. Two-Speed Active Buzzer Pulses

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Day_9.3_Changing_Tone_of_Active_Buzzer/Day_9.3_Changing_Tone_of_Active_Buzzer.ino` · Day 9.3 · Difficulty **2/5**

## What it does

Alternates 100 fast pulses (1 ms) and 100 slower pulses (2 ms) on an active buzzer to vary the click/pulse rate.

## What you learn

active buzzer, for loop, pulse rate, delay

## Hardware required

- Arduino UNO (or compatible)
- Active buzzer

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `8` | Active buzzer (+) | − to GND |

![Wiring diagram for Two-Speed Active Buzzer Pulses](wiring.png)

> Vector source: [`wiring.svg`](wiring.svg) (identical sheet, scales without blurring) · Machine-readable pin/netlist data: [`wiring.json`](wiring.json) — usable to rebuild the circuit in free tools such as Wokwi, Tinkercad Circuits or Fritzing (see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

> Schematic not rendering? [Open the full schematic index](https://qabellox.github.io/arduino-zero-to-hero/schematics.html) — all 71 sheets drawn inline on one page.

### Step-by-step hookup

1. Active buzzer + to pin 8, − to GND.
2. Compare the brisk and slower pulse trains; note this is rate modulation, not true frequency synthesis.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-9-3-active-buzzer-two-rates.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload.

**Serial Monitor:** No Serial output.



## Polishing notes (changes from the original sketch)

- Documented why an active buzzer cannot produce arbitrary musical pitches — see Day_9.4 and Day_9.5 for passive-buzzer tone generation.

