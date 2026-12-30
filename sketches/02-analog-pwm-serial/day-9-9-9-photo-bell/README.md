# 31. Light-Controlled Bell (Timed Tone)

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Day_9.9.9_Photo-Buzzer_Bell_Sound_Deepseek/Day_9.9.9_Photo-Buzzer_Bell_Sound_Deepseek.ino` · Day 9.9.9 · Difficulty **2/5**

## What it does

Plays a 100 ms tone at a frequency mapped 100–2000 Hz from light level; silence between bursts.

## What you learn

tone(freq, duration), map(), LDR, non-latching sound

## Hardware required

- Arduino UNO (or compatible)
- LDR, 10 kΩ resistor, passive buzzer

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `A0` | LDR divider midpoint | 5 V → LDR → A0 → 10 kΩ → GND |
| `8` | Passive buzzer (+) | − to GND |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/02-analog-pwm-serial/day-9-9-9-photo-bell/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-9-9-9-photo-bell).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Wire the LDR divider to A0 and passive buzzer + to pin 8, − to GND.
2. Compare the staccato bell effect with the continuous tone in Day 9.9.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-9-9-9-photo-bell.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — prints `Light: ... | Freq: ...` every 100 ms.



## Polishing notes (changes from the original sketch)

- Documented the three-argument `tone(pin, frequency, duration)` form and how it differs from continuous `tone()`.

