# 39. DC Motor Forward at Full Speed

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 3 — Actuators, Motors & Sensors
> Original source: `Day_15__DC_Motor/Day_15__DC_Motor.ino` · Day 15 · Difficulty **1/5**

## What it does

Minimum DC motor demo: dir1 HIGH, dir2 LOW, speed pin HIGH → motor spins forward at full speed.

## What you learn

H-bridge direction pins, PWM speed pin, motor driver

## Hardware required

- Arduino UNO (or compatible)
- DC motor, L298N (or TB6612FNG) motor driver, external motor supply

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `5` | Driver EN / PWM speed | Driver motor supply to external battery |
| `4` | Driver IN1 (dir1) | Motor across driver OUT1/OUT2 |
| `3` | Driver IN2 (dir2) | Common GND with Arduino |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/03-actuators-sensors/day-15-1-dc-motor-basic/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-15-1-dc-motor-basic).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Connect motor to the driver's OUT1/OUT2 terminals and an external battery to the driver's motor supply.
2. Wire IN1 → pin 4, IN2 → pin 3, EN/PWM → pin 5, and tie driver GND to Arduino GND.
3. IN1=HIGH / IN2=LOW selects forward; swapping them reverses the motor.

> **Safety:** power motors, WS2812 strips and high-current loads from an external supply sized for the load, never from an Arduino I/O pin. Tie all grounds together (Arduino GND ↔ external supply GND). Double-check polarity before powering.

## Upload & run

1. Open `day-15-1-dc-motor-basic.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud initialised (no required input).



## Polishing notes (changes from the original sketch)

- Changed `digitalWrite(speedPin, Speed)` to `analogWrite()` so the `Speed` variable actually controls PWM duty cycle.
- Documented the H-bridge truth table (IN1/IN2) and why motor current must not come from an Arduino pin.

