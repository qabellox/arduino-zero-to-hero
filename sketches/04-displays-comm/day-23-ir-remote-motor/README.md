# 52. IR Remote Motor Controller

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 4 — Displays & Serial Protocols
> Original source: `Day_23_IR_Sensor_With_Motor/Day_23_IR_Sensor_With_Motor.ino` · Day 23 · Difficulty **3/5**

## What it does

Extends the IR decoder with a motor driver: remote ONE drives forward, TWO reverses, OFF stops; other keys print their names.

## What you learn

IRremote.hpp, H-bridge motor control, pin conflict avoidance, remote command mapping

## Hardware required

- Arduino UNO (or compatible)
- IR receiver, NEC remote, DC motor + L298N/TB6612FNG driver, external motor supply

## Libraries

`IRremote by Armin Joachimsmeyer`
Headers in code: `IRremote.hpp`

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `6` | IR Receiver OUT | IR VCC → 5 V, GND → GND |
| `5` | Driver EN / PWM | External motor supply |
| `4` | Driver IN1 (dir1) | Motor to OUT1/OUT2; common GND |
| `3` | Driver IN2 (dir2) | — |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/04-displays-comm/day-23-ir-remote-motor/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-23-ir-remote-motor).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. IR receiver OUT → pin 6 (moved off pin 4 to avoid colliding with the motor driver).
2. Motor driver: EN → 5, IN1 → 4, IN2 → 3; motor + battery to driver; tie driver GND to Arduino GND.
3. Press ONE (0xC) for forward at full speed, TWO (0x18) for reverse, OFF (0x45) to stop.

> **Safety:** power motors, WS2812 strips and high-current loads from an external supply sized for the load, never from an Arduino I/O pin. Tie all grounds together (Arduino GND ↔ external supply GND). Double-check polarity before powering.

## Upload & run

1. Open `day-23-ir-remote-motor.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 115200 baud — prints the remote key name; change Serial Monitor baud to 115200.



## Polishing notes (changes from the original sketch)

- Fixed a real hardware pin conflict: the original used pin 4 for BOTH the IR receiver and motor direction pin `dir1`. IR data is now on pin 6.
- Added the `driveMotor()` helper and wired the ONE/TWO/OFF remote codes to forward/reverse/stop (the original declared the motor pins but never drove them).
- Documented the 115200 baud rate.

