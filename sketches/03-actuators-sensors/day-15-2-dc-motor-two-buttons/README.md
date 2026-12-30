# 40. Two-Button DC Motor Speed & Direction

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 3 — Actuators, Motors & Sensors
> Original source: `Day_15_DC_Motor_with_Push_Buttons/Day_15_DC_Motor_with_Push_Buttons.ino` · Day 15 · Difficulty **3/5**

## What it does

Button 1 drives the motor forward and ramps speed; button 2 reverses direction and ramps; releasing both stops the motor.

## What you learn

PWM speed ramp, direction control, INPUT_PULLUP, state clamping

## Hardware required

- Arduino UNO (or compatible)
- DC motor + L298N/TB6612FNG driver, 2 push buttons, external motor supply

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `5` | Driver EN / PWM | External motor supply |
| `4` | Driver IN1 | Motor to OUT1/OUT2 |
| `3` | Driver IN2 | Common GND |
| `8` | Forward button | Other side to GND (INPUT_PULLUP) |
| `9` | Reverse button | Other side to GND (INPUT_PULLUP) |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/03-actuators-sensors/day-15-2-dc-motor-two-buttons/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-15-2-dc-motor-two-buttons).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Connect IN1 → pin 4, IN2 → pin 3, EN/PWM → pin 5; motor and battery to the driver; common GND with Arduino.
2. Button 1 between pin 8 and GND (forward), button 2 between pin 9 and GND (reverse).
3. Hold a button to ramp speed quickly by 100 up to 100, then by 10 to 255; release both to stop.

> **Safety:** power motors, WS2812 strips and high-current loads from an external supply sized for the load, never from an Arduino I/O pin. Tie all grounds together (Arduino GND ↔ external supply GND). Double-check polarity before powering.

## Upload & run

1. Open `day-15-2-dc-motor-two-buttons.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud initialised (no required input).



## Polishing notes (changes from the original sketch)

- Removed the `&& Speed < 255` guard from the reverse branch: once speed reached 255, neither button could respond and the motor stayed stuck at full speed.
- Documented the step ramp (100 per press below 100, then 10) and the stop-on-release branch.

