# 33. Serial-Controlled Servo Angle

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 3 — Actuators, Motors & Sensors
> Original source: `Day_11_Servos/Day_11_Servos.ino` · Day 11 · Difficulty **2/5**

## What it does

Type an angle (0–180) in Serial Monitor to position a hobby servo on pin 9.

## What you learn

Servo library, attach/write, Serial.parseInt, blocking input wait

## Hardware required

- Arduino UNO (or compatible)
- SG90 / MG995 hobby servo, external 5 V supply (≥1 A)

## Libraries

`Servo (built-in)`
Headers in code: `Servo.h`

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `9` | Servo signal (orange/yellow) | Servo power to external 5 V, brown/black to GND |
| `5 V / GND` | Common ground | Arduino GND must connect to external supply GND |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/03-actuators-sensors/day-11-servo-from-serial/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-11-servo-from-serial).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Connect the servo signal wire to pin 9.
2. Power the servo from an external 5 V supply (a USB port usually cannot supply stall current).
3. Join the external supply GND to Arduino GND — without a common ground the servo will jitter or not move.
4. Send an integer 0–180 in Serial Monitor; the sketch prints 'What Angle for the Servo?' first.

> **Safety:** power motors, WS2812 strips and high-current loads from an external supply sized for the load, never from an Arduino I/O pin. Tie all grounds together (Arduino GND ↔ external supply GND). Double-check polarity before powering.

## Upload & run

1. Open `day-11-servo-from-serial.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — enter an angle when prompted. On ESP32 use ESP32Servo instead of Servo.



## Polishing notes (changes from the original sketch)

- Removed the typo `co` before `#include <Servo.h>` (compile error in the original).
- Removed the stray semicolon after `while (Serial.available()==0)` that made the empty block misleading.
- Clamped the parsed angle to 0–180 so an out-of-range command cannot overdrive the servo.

