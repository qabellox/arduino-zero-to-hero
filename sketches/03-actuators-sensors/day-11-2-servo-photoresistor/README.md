# 35. Light-Tracking Servo (Sun Tracker)

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 3 — Actuators, Motors & Sensors
> Original source: `Day_11.2_Servos_with_Photoresistor/Day_11.2_Servos_with_Photoresistor.ino` · Day 11.2 · Difficulty **2/5**

## What it does

Maps the LDR's light reading (0–1023) proportionally onto a servo angle (0–180°), like a simple sun tracker.

## What you learn

map analog → angle, Servo.write, LDR, proportional control

## Hardware required

- Arduino UNO (or compatible)
- Hobby servo, LDR, 10 kΩ resistor, external 5 V servo supply

## Libraries

`Servo (built-in)`
Headers in code: `Servo.h`

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `A0` | LDR divider midpoint | 5 V → LDR → A0 → 10 kΩ → GND |
| `9` | Servo signal | External 5 V supply; common GND |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/03-actuators-sensors/day-11-2-servo-photoresistor/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-11-2-servo-photoresistor).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Build the LDR divider into A0 as in Day 9.6.
2. Connect servo signal to pin 9, servo power to external 5 V, and tie grounds together.
3. Shine a torch on the LDR and watch the servo sweep proportionally; Serial prints both values.

> **Safety:** power motors, WS2812 strips and high-current loads from an external supply sized for the load, never from an Arduino I/O pin. Tie all grounds together (Arduino GND ↔ external supply GND). Double-check polarity before powering.

## Upload & run

1. Open `day-11-2-servo-photoresistor.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — prints `Light: <0-1023> | Servo Angle: <0-180>` every second.



## Polishing notes (changes from the original sketch)

- Added comments for the `(180./1023.) * lightVal` proportional scaling and servo power grounding.

