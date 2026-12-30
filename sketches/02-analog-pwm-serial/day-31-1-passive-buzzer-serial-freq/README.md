# 32. Serial Frequency Genie (Function with Return)

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Day_31.1_Passive_Buzzer/Day_31.1_Passive_Buzzer.ino` · Day 31.1 · Difficulty **2/5**

## What it does

Prompts for a frequency (100–5000 Hz) in Serial Monitor and plays it for 1 second, then stops.

## What you learn

user-defined function, return value, Serial.parseInt, tone() / noTone()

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

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/02-analog-pwm-serial/day-31-1-passive-buzzer-serial-freq/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-31-1-passive-buzzer-serial-freq).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Passive buzzer + to pin 8, − to GND.
2. Enter a frequency such as 440 (A4) at 9600 baud to hear it for 1 s.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-31-1-passive-buzzer-serial-freq.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — prompts 'Input tone frequency (100-5000):' and waits for an integer.



## Polishing notes (changes from the original sketch)

- Removed the unused, uninitialized `freq` variable passed into `playTone()`; the function now takes no parameter and still returns the parsed frequency.
- Documented `tone()` + `noTone()` pairing and the return-value pattern.

