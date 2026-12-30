# 23. Potentiometer Threshold Alarm (Active Buzzer)

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Day_9.2_Active_Buzzer_with_Potentiometer/Day_9.2_Active_Buzzer_with_Potentiometer.ino` · Day 9.2 · Difficulty **1/5**

## What it does

Sounds an active buzzer whenever the potentiometer reading exceeds 1000 and prints the live ADC value.

## What you learn

analogRead, if / else, threshold = 1000, active buzzer

## Hardware required

- Arduino UNO (or compatible)
- 10 kΩ potentiometer, active buzzer

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `A0` | Potentiometer wiper | Outer legs to 5 V and GND |
| `8` | Active buzzer (+) | − to GND |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/02-analog-pwm-serial/day-9-2-active-buzzer-pot/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-9-2-active-buzzer-pot).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Potentiometer wiper to A0, outer legs to 5 V / GND.
2. Active buzzer + to pin 8, − to GND. Turn the knob past ~4.9 V to trigger.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-9-2-active-buzzer-pot.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — prints the raw A0 reading.



## Polishing notes (changes from the original sketch)

- Added comments on the threshold and the difference from passive-buzzer pitch control.

