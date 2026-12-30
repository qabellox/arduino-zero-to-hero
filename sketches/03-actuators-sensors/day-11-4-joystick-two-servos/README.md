# 36. 2-Axis Joystick Pan-Tilt with Buzzer

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 3 — Actuators, Motors & Sensors
> Original source: `Day_11.4_Joystick_with_Servos/Day_11.4_Joystick_with_Servos.ino` · Day 11.4 · Difficulty **3/5**

## What it does

Maps joystick X and Y independently to two servos (pan/tilt) and sounds a buzzer when the joystick button is pressed.

## What you learn

two servos, 2-axis analog mapping, INPUT_PULLUP, digital buzzer

## Hardware required

- Arduino UNO (or compatible)
- 2 hobby servos, XY joystick module, passive/active buzzer, external 5 V supply

## Libraries

`Servo (built-in)`
Headers in code: `Servo.h`

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `A0` | Joystick VRx → Servo 1 | Joystick 5 V / GND |
| `A1` | Joystick VRy → Servo 2 | Joystick 5 V / GND |
| `2` | Joystick SW | Other side to GND (INPUT_PULLUP) |
| `9` | Servo 1 signal (X-axis) | External 5 V; common GND |
| `10` | Servo 2 signal (Y-axis) | External 5 V; common GND |
| `3` | Buzzer (+) | − to GND |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/03-actuators-sensors/day-11-4-joystick-two-servos/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-11-4-joystick-two-servos).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Wire joystick VRx → A0, VRy → A1, SW → pin 2, +5V/GND appropriately.
2. Attach servo 1 signal to pin 9 and servo 2 signal to pin 10; power both from external 5 V with common GND.
3. Buzzer + to pin 3, − to GND. Moving the stick aims the two servos; pressing the stick sounds the buzzer.

> **Safety:** power motors, WS2812 strips and high-current loads from an external supply sized for the load, never from an Arduino I/O pin. Tie all grounds together (Arduino GND ↔ external supply GND). Double-check polarity before powering.

## Upload & run

1. Open `day-11-4-joystick-two-servos.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud initialised (no required input).



## Polishing notes (changes from the original sketch)

- Documented the independent X/Y mapping (the original comment noted an earlier bug where both servos followed one axis).

