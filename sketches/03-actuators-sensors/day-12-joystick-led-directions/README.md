# 37. Joystick 4-Direction LED + Button Tone

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 3 — Actuators, Motors & Sensors
> Original source: `Day_12_Joystick_with_LED/Day_12_Joystick_with_LED.ino` · Day 12 · Difficulty **3/5**

## What it does

Threshold detection on joystick X/Y lights left/right/up/down LEDs; pressing the stick plays a 2000 Hz beep via `tone()`.

## What you learn

threshold/decade band, if / else if, tone() with duration, noTone()

## Hardware required

- Arduino UNO (or compatible)
- XY joystick, 4 LEDs, 4 × 220 Ω resistors, passive buzzer

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `A0` | Joystick VRx | Joystick 5 V / GND |
| `A1` | Joystick VRy | Joystick 5 V / GND |
| `2` | Joystick SW | Other side to GND (INPUT_PULLUP) |
| `13` | Red LED (down) | Via 220 Ω to GND |
| `10` | Yellow LED (up) | Via 220 Ω to GND |
| `9` | Blue LED (left) | Via 220 Ω to GND |
| `12` | Green LED (right) | Via 220 Ω to GND |
| `3` | Passive buzzer (+) | − to GND |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/03-actuators-sensors/day-12-joystick-led-directions/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-12-joystick-led-directions).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Wire joystick VRx → A0, VRy → A1, SW → pin 2.
2. Each LED anode via 220 Ω to its pin (see table), cathodes to GND.
3. Buzzer + to pin 3, − to GND. Push the stick to each extreme to light the matching LED; press the stick for a 200 ms tone.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-12-joystick-led-directions.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — prints live `X:` and `Y:` values for threshold calibration.



## Polishing notes (changes from the original sketch)

- Documented the four constants `X_MIN/X_MAX/Y_MIN/Y_MAX` (50 / 1000) as the dead-zone calibration knobs.

