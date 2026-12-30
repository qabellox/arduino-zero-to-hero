# 13. Blink LED N Times from Serial Input

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Day_7_Reading_Numbers_From_Serial_Monitor/Day_7_Reading_Numbers_From_Serial_Monitor.ino` · Day 7 · Difficulty **1/5**

## What it does

Asks the user how many times to blink an LED, reads an integer with `Serial.parseInt()`, then blinks that many times.

## What you learn

Serial.parseInt, blocking wait for input, for loop

## Hardware required

- Arduino UNO (or compatible)
- LED, 220 Ω resistor, breadboard, jumper wires

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `12` | Red LED (anode via 220 Ω) | Cathode to GND |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/02-analog-pwm-serial/day-7-serial-blink-count/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-7-serial-blink-count).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. LED anode via 220 Ω to pin 12, cathode to GND.
2. Type a number in Serial Monitor (with 'Send' or Enter) to set the blink count.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-7-serial-blink-count.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — sends 'How Many Times Do You Want The LED to Blink?' and waits for a number.



## Polishing notes (changes from the original sketch)

- Added comments on `while (Serial.available() == 0)` and `parseInt()`.

