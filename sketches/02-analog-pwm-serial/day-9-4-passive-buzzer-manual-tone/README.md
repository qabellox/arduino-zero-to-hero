# 25. Manual Square-Wave Pitch with Potentiometer

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Day_9.4_Passive_Buzzer_with_Potentiometer/Day_9.4_Passive_Buzzer_with_Potentiometer.ino` · Day 9.4 · Difficulty **2/5**

## What it does

Builds a square wave in software: maps A0 to a half-period 60–10000 µs and flips the passive buzzer pin each half-period.

## What you learn

delayMicroseconds, frequency from half-period, passive buzzer, analog scaling

## Hardware required

- Arduino UNO (or compatible)
- 10 kΩ potentiometer, passive buzzer

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `A0` | Potentiometer wiper | Outer legs to 5 V and GND |
| `8` | Passive buzzer (+) | − to GND |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/02-analog-pwm-serial/day-9-4-passive-buzzer-manual-tone/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-9-4-passive-buzzer-manual-tone).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Potentiometer wiper to A0, outer legs to 5 V / GND; passive buzzer + to pin 8, − to GND.
2. Turning the knob changes the delay and hence the pitch continuously.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-9-4-passive-buzzer-manual-tone.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload.

**Serial Monitor:** No Serial output.



## Polishing notes (changes from the original sketch)

- Documented the half-period → frequency math (`f = 1 / (2 × toneVal)`) and why `int` truncates microsecond values.

