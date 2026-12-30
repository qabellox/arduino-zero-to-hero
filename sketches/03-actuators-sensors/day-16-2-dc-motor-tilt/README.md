# 42. Tilt-Switch Safety Cutoff for DC Motor

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 3 — Actuators, Motors & Sensors
> Original source: `Day_16_DC_motor_with_Tilt_Switch/Day_16_DC_motor_with_Tilt_Switch.ino` · Day 16 (variant) · Difficulty **2/5**

## What it does

Runs the motor forward at a conservative PWM speed (180) only while the tilt switch is closed; otherwise cuts power to zero.

## What you learn

tilt switch, INPUT_PULLUP, fail-safe stop, PWM speed

## Hardware required

- Arduino UNO (or compatible)
- DC motor + driver, tilt switch, external motor supply

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `7` | Tilt switch | Other side to GND (INPUT_PULLUP) |
| `5` | Driver EN / PWM | External motor supply |
| `4` | Driver IN1 | Motor to OUT1/OUT2 |
| `3` | Driver IN2 | Common GND |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/03-actuators-sensors/day-16-2-dc-motor-tilt/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-16-2-dc-motor-tilt).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Tilt switch between pin 7 and GND; motor driver IN1 → 4, IN2 → 3, EN → 5; common GND.
2. Tilt the enclosure to start/stop — a simple tip-over safety interlock.

> **Safety:** power motors, WS2812 strips and high-current loads from an external supply sized for the load, never from an Arduino I/O pin. Tie all grounds together (Arduino GND ↔ external supply GND). Double-check polarity before powering.

## Upload & run

1. Open `day-16-2-dc-motor-tilt.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload.

**Serial Monitor:** No Serial output.



## Polishing notes (changes from the original sketch)

- Documented `Speed = 180` as a deliberate safety reduction from 255 and the fail-safe stop branch (`EN = 0`, both direction pins LOW).

