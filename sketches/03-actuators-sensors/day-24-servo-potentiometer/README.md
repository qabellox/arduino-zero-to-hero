# 45. Potentiometer-Controlled Servo

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 3 — Actuators, Motors & Sensors
> Original source: `Day_24_Servo_With_Potentiometer/Day_24_Servo_With_Potentiometer.ino` · Day 24 · Difficulty **2/5**

## What it does

Turns a potentiometer to sweep a servo smoothly; the mapping is reversed (0 V → 180°, 5 V → 0°).

## What you learn

Servo.write, analogRead, reverse linear mapping, constrain

## Hardware required

- Arduino UNO (or compatible)
- Hobby servo, 10 kΩ potentiometer, external 5 V servo supply

## Libraries

`Servo (built-in)`
Headers in code: `Servo.h`

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `A0` | Potentiometer wiper | Outer legs to 5 V and GND |
| `11` | Servo signal | External 5 V; common GND |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/03-actuators-sensors/day-24-servo-potentiometer/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-24-servo-potentiometer).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Potentiometer wiper to A0, outer legs to 5 V / GND.
2. Servo signal to pin 11, servo power to external 5 V, common GND with Arduino.
3. Turning the knob toward 5 V moves the servo toward 0°; toward GND moves it toward 180°.

> **Safety:** power motors, WS2812 strips and high-current loads from an external supply sized for the load, never from an Arduino I/O pin. Tie all grounds together (Arduino GND ↔ external supply GND). Double-check polarity before powering.

## Upload & run

1. Open `day-24-servo-potentiometer.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud initialised (no required input).



## Polishing notes (changes from the original sketch)

- Converted the float expression to `int` and clamped to 0–180° before `myServo.write()`.
- Documented the reversed mapping so the wiring behaviour is explicit.

