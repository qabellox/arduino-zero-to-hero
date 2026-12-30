# 38. 28BYJ-48 Stepper One Revolution per Press

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 3 — Actuators, Motors & Sensors
> Original source: `Day_14_Stepper_Motors/Day_14_Stepper_Motors.ino` · Day 14 · Difficulty **2/5**

## What it does

Drives a 28BYJ-48 stepper one full revolution forward when the button is held and one revolution backward when released.

## What you learn

Stepper library, steps per revolution, half-stepping, INPUT_PULLUP

## Hardware required

- Arduino UNO (or compatible)
- 28BYJ-48 stepper motor + ULN2003 driver board, push button, external 5 V supply

## Libraries

`Stepper (built-in)`
Headers in code: `Stepper.h`

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `8` | ULN2003 IN1 | ULN2003 VCC to external 5 V, GND to Arduino GND |
| `9` | ULN2003 IN2 | Motor to ULN2003 connector |
| `10` | ULN2003 IN3 | — |
| `11` | ULN2003 IN4 | — |
| `2` | Push button | Other side to GND (INPUT_PULLUP) |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/03-actuators-sensors/day-14-stepper-28byj48/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-14-stepper-28byj48).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Connect ULN2003 inputs IN1..IN4 to pins 8, 9, 10, 11 in that exact order (`Stepper myStepper(spr, 8,9,10,11)`).
2. Power the ULN2003 from an external 5 V supply; join its GND to Arduino GND.
3. Button between pin 2 and GND. Press for +2048 steps, release for −2048 steps.

> **Safety:** power motors, WS2812 strips and high-current loads from an external supply sized for the load, never from an Arduino I/O pin. Tie all grounds together (Arduino GND ↔ external supply GND). Double-check polarity before powering.

## Upload & run

1. Open `day-14-stepper-28byj48.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud initialised (no required input).



## Polishing notes (changes from the original sketch)

- Documented `spr = 2048` (half-step mode of the 28BYJ-48 gearbox) and the need for external motor power.

