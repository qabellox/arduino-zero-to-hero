# 48. 4-Button Stepper Quarter/Half Turn

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 3 — Actuators, Motors & Sensors
> Original source: `Day_33_Stepper_Motor/Day_33_Stepper_Motor.ino` · Day 33 · Difficulty **3/5**

## What it does

Four buttons command +¼ turn, +½ turn, −¼ turn and −½ turn on a 28BYJ-48 stepper motor.

## What you learn

Stepper.step, quarter/half revolution, 4-button control, INPUT_PULLUP

## Hardware required

- Arduino UNO (or compatible)
- 28BYJ-48 stepper + ULN2003 driver, 4 push buttons, external 5 V supply

## Libraries

`Stepper (built-in)`
Headers in code: `Stepper.h`

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `2` | ULN2003 IN1 | ULN2003 VCC → external 5 V, GND → Arduino GND |
| `3` | ULN2003 IN2 | Motor to driver |
| `4` | ULN2003 IN3 | — |
| `5` | ULN2003 IN4 | — |
| `11` | Button: +¼ turn | Other side to GND (INPUT_PULLUP) |
| `10` | Button: +½ turn | Other side to GND (INPUT_PULLUP) |
| `9` | Button: −¼ turn | Other side to GND (INPUT_PULLUP) |
| `8` | Button: −½ turn | Other side to GND (INPUT_PULLUP) |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/03-actuators-sensors/day-33-stepper-four-buttons/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-33-stepper-four-buttons).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. ULN2003 IN1..IN4 → pins 2, 3, 4, 5 in that order; power from external 5 V with common GND.
2. Wire buttons from pins 11, 10, 9, 8 to GND (quarter forward, half forward, quarter back, half back).

> **Safety:** power motors, WS2812 strips and high-current loads from an external supply sized for the load, never from an Arduino I/O pin. Tie all grounds together (Arduino GND ↔ external supply GND). Double-check polarity before powering.

## Upload & run

1. Open `day-33-stepper-four-buttons.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload.

**Serial Monitor:** No Serial output.



## Polishing notes (changes from the original sketch)

- Corrected `2038` → `2048` steps/revolution to match the 28BYJ-48 half-step count used in Day 14 and Hackathon-2.
- Renamed the variable from `step` to `stepsPerRev` to avoid confusion with `Stepper::step()`.
- Moved `setSpeed(speed)` into `setup()` (it only needs to be set once) — see the polished code.

