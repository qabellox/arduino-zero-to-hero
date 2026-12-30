# 26. Potentiometer Pitch with tone()

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Day_9.5_Passive_Buzzer_with_Potentiometer__Deepseek_/Day_9.5_Passive_Buzzer_with_Potentiometer__Deepseek_.ino` · Day 9.5 · Difficulty **2/5**

## What it does

Replaces the hand-rolled square wave with Arduino's `tone()`, mapping the potentiometer to 50–4000 Hz.

## What you learn

tone(), map(), passive buzzer, frequency 50–4000 Hz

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

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/02-analog-pwm-serial/day-9-5-passive-buzzer-tone-fn/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-9-5-passive-buzzer-tone-fn).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Potentiometer wiper to A0, outer legs to 5 V / GND; passive buzzer + to pin 8, − to GND.
2. Compare the smooth pitch sweep with Day 9.4's manual square wave.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-9-5-passive-buzzer-tone-fn.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload.

**Serial Monitor:** No Serial output.



## Polishing notes (changes from the original sketch)

- Documented `map()` and the commented-out `noTone()` threshold example.

