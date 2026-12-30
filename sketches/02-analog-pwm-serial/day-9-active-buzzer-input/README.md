# 20. Serial-Triggered Active Buzzer

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Day_9_ Active Buzzer/Day_9_Buzzer.ino` · Day 9 · Difficulty **1/5**

## What it does

Type a number greater than 10 in Serial Monitor to drive an active buzzer HIGH for 2 seconds.

## What you learn

active vs passive buzzer, Serial.parseInt, threshold if

## Hardware required

- Arduino UNO (or compatible)
- Active buzzer (built-in oscillator)

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `8` | Active buzzer (+) | − to GND; HIGH = ON |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/02-analog-pwm-serial/day-9-active-buzzer-input/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-9-active-buzzer-input).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Active buzzer + to pin 8, − to GND.
2. Send any integer > 10 in Serial Monitor to sound the buzzer for 2 s.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-9-active-buzzer-input.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — sends 'Please input your number' and waits for an integer.



## Polishing notes (changes from the original sketch)

- Documented why an active buzzer only needs `digitalWrite` (it generates its own tone), unlike the passive-buzzer sketches that follow.

