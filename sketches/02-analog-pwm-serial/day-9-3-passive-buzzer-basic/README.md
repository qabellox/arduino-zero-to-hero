# 21. Passive Buzzer First Beep

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Day 9.3 Passive_Buzzer/Passive_Buzzer.ino` · Day 9.3 · Difficulty **1/5**

## What it does

Generates a 100 Hz square wave on a passive buzzer by alternating HIGH/LOW with 5 ms delays.

## What you learn

passive buzzer, square wave, delayMicroseconds vs delay

## Hardware required

- Arduino UNO (or compatible)
- Passive buzzer

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `8` | Passive buzzer (+) | − to GND |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/02-analog-pwm-serial/day-9-3-passive-buzzer-basic/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-9-3-passive-buzzer-basic).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Passive buzzer + to pin 8, − to GND (current-limiting 100 Ω resistor optional).
2. The 5 ms HIGH / 5 ms LOW cycle produces a 100 Hz tone.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-9-3-passive-buzzer-basic.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload.

**Serial Monitor:** No Serial output.



## Polishing notes (changes from the original sketch)

- Documented unused `buzzTime` variable and the frequency = 1 / (2 × half-period) relationship.

