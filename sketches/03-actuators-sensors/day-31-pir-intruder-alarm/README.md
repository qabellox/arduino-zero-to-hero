# 46. PIR Motion Intruder Alarm

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 3 — Actuators, Motors & Sensors
> Original source: `Day_31_PIR_Motion_Sensor/Day_31_PIR_Motion_Sensor.ino` · Day 31 · Difficulty **2/5**

## What it does

Monitors a PIR sensor on pin 2; when motion is detected it prints 'Intruder Detected' and sounds the buzzer on pin 3.

## What you learn

PIR sensor, digital input, function decomposition, alarm output

## Hardware required

- Arduino UNO (or compatible)
- HC-SR501 PIR motion sensor, passive/active buzzer

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `2` | PIR OUT | PIR VCC → 5 V (or 9 V per module), GND → GND |
| `3` | Buzzer (+) | − to GND |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/03-actuators-sensors/day-31-pir-intruder-alarm/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-31-pir-intruder-alarm).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. HC-SR501: VCC → 5 V, GND → GND, OUT → pin 2. Allow ~30–60 s warm-up after power-on.
2. Buzzer + to pin 3, − to GND.
3. Wave in front of the PIR: Serial prints 'Intruder Detected' and the buzzer sounds; when clear it prints 'Monitoring......Area Clear'.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-31-pir-intruder-alarm.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — prints motion status every 100 ms.



## Polishing notes (changes from the original sketch)

- Wired up the declared-but-unused `buzzPin = 3` with `tone()`/`noTone()` so the hardware named in the sketch actually produces an alarm.
- Changed two separate `if` statements into `if / else` and fixed the misleading 'Fixed the typo' comments.

