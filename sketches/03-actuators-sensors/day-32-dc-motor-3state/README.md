# 47. 3-State DC Motor Controller (Forward / Stop / Reverse)

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 3 — Actuators, Motors & Sensors
> Original source: `Day_32_DC_Motor_pushbutton_Potentiometer/Day_32_DC_Motor_pushbutton_Potentiometer.ino` · Day 32 · Difficulty **3/5**

## What it does

A single button cycles the motor through Forward → Stop → Reverse, while a potentiometer sets PWM speed.

## What you learn

state machine, modulo counter, rising/falling edge, map analog → PWM

## Hardware required

- Arduino UNO (or compatible)
- DC motor + L298N/TB6612FNG driver, push button, potentiometer, external motor supply

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `10` | Driver IN1 (forward) | External motor supply |
| `9` | Driver IN2 (reverse) | Motor to OUT1/OUT2; common GND |
| `4` | Mode button | Other side to GND (INPUT_PULLUP) |
| `A0` | Speed potentiometer wiper | Outer legs to 5 V and GND |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/03-actuators-sensors/day-32-dc-motor-3state/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-32-dc-motor-3state).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. IN1 → pin 10, IN2 → pin 9; motor and battery to the driver; tie driver GND to Arduino GND.
2. Button between pin 4 and GND; potentiometer wiper to A0, outer legs to 5 V / GND.
3. Each press advances the 3-state cycle (Forward, Stop, Reverse); the pot sets speed 0–255.

> **Safety:** power motors, WS2812 strips and high-current loads from an external supply sized for the load, never from an Arduino I/O pin. Tie all grounds together (Arduino GND ↔ external supply GND). Double-check polarity before powering.

## Upload & run

1. Open `day-32-dc-motor-3state.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud initialised (no required input).



## Polishing notes (changes from the original sketch)

- Documented the modulo-3 state variable `rem = butCount % 3` and `butOld` edge detection.
- Removed unused `oldVal` and `buttonPressed` variables.

