# 22. Passive Buzzer Pulse Experiment

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Passive_Buzzer/Passive_Buzzer.ino` · Standalone experiment · Difficulty **1/5**

## What it does

A minimal 1 ms HIGH / 4 ms LOW pulse train on pin 3 — a quick experiment in duty cycle and pitch.

## What you learn

passive buzzer, asymmetric duty cycle, delayMicroseconds

## Hardware required

- Arduino UNO (or compatible)
- Passive buzzer

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `3` | Passive buzzer (+) | − to GND |

![Wiring diagram for Passive Buzzer Pulse Experiment](wiring.png)

> Vector source: [`wiring.svg`](wiring.svg) (identical sheet, scales without blurring) · Machine-readable pin/netlist data: [`wiring.json`](wiring.json) — usable to rebuild the circuit in free tools such as Wokwi, Tinkercad Circuits or Fritzing (see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

> Schematic not rendering? [Open the full schematic index](https://qabellox.github.io/arduino-zero-to-hero/schematics.html) — all 71 sheets drawn inline on one page.

### Step-by-step hookup

1. Passive buzzer + to pin 3, − to GND.
2. The comment suggests swapping `delay()` for `delayMicroseconds()` to reach audible ultrasonic-range frequencies.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `passive-buzzer-standalone.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload.

**Serial Monitor:** No Serial output.



## Polishing notes (changes from the original sketch)

- Added comments explaining duty cycle and why `delay()` values here are too slow for a clean musical pitch.

