# 41. Joystick Speed & Direction DC Motor

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 3 — Actuators, Motors & Sensors
> Original source: `Day_16_DC_Motor_with_Joystick/Day_16_DC_Motor_with_Joystick.ino` · Day 16 · Difficulty **3/5**

## What it does

Uses joystick Y-axis (A1) for proportional speed and direction: <320 forward, >350 reverse, 320–350 stop.

## What you learn

analog dead band, proportional PWM, joystick Y-axis, H-bridge

## Hardware required

- Arduino UNO (or compatible)
- DC motor + driver, XY joystick module, external motor supply

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `A1` | Joystick VRy | Joystick 5 V / GND |
| `5` | Driver EN / PWM | External motor supply |
| `4` | Driver IN1 | Motor to OUT1/OUT2 |
| `3` | Driver IN2 | Common GND |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/03-actuators-sensors/day-16-1-dc-motor-joystick/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-16-1-dc-motor-joystick).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Connect joystick VRy → A1, +5V/GND appropriately.
2. Motor driver IN1 → 4, IN2 → 3, EN → 5; external battery to driver; common GND with Arduino.
3. Push the stick up/down for proportional forward/reverse speed; centre dead band stops the motor.

> **Safety:** power motors, WS2812 strips and high-current loads from an external supply sized for the load, never from an Arduino I/O pin. Tie all grounds together (Arduino GND ↔ external supply GND). Double-check polarity before powering.

## Upload & run

1. Open `day-16-1-dc-motor-joystick.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — prints the raw A1 joystick value every 500 ms.



## Polishing notes (changes from the original sketch)

- Replaced `digitalWrite()` with `analogWrite()` on the PWM enable pin so speed is proportional rather than full-on/full-off.
- Documented the 320–350 centre dead band (adjust for your joystick's real centre).

