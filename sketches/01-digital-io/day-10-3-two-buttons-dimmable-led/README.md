# 07. Two-Button Dimmable LED with Buzzer Limits

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 1 — Digital I/O & Decisions
> Original source: `Day_10.3_Push_Buttons_with_Dimmable_LED/Day_10.3_Push_Buttons_with_Dimmable_LED.ino` · Day 10.3 · Difficulty **2/5**

## What it does

One button increases LED brightness in steps of 10, the other decreases it; hitting 0 or 255 sounds a 500 ms buzzer warning.

## What you learn

PWM analogWrite, external pull-up, clamping, buzzer feedback, debounce

## Hardware required

- Arduino UNO (or compatible)
- Red LED, 220 Ω resistor, 2 push buttons, 2 × 10 kΩ pull-up resistors, active or passive buzzer

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `7` | Button 1 (brighter) | Button to GND; 10 kΩ pull-up from pin to 5 V (active LOW) |
| `2` | Button 2 (dimmer) | Button to GND; 10 kΩ pull-up from pin to 5 V (active LOW) |
| `9` | Red LED (anode via 220 Ω) | PWM pin; cathode to GND |
| `4` | Buzzer | Buzzer + to pin 4, − to GND |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/01-digital-io/day-10-3-two-buttons-dimmable-led/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-10-3-two-buttons-dimmable-led).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Wire each button between its input pin (7, 2) and GND, with a 10 kΩ pull-up resistor from that pin to 5 V. Pressing reads LOW, matching `if (buttonVal == LOW)`.
2. LED anode via 220 Ω to PWM pin 9, cathode to GND.
3. Connect buzzer positive lead to pin 4 and negative to GND (HIGH triggers the limit warning).
4. Hold the buttons to ramp brightness between 0 and 255; the Serial Monitor shows both button states.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-10-3-two-buttons-dimmable-led.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — prints `Button 1 = ...` and `Button 2 = ...` on every loop.



## Polishing notes (changes from the original sketch)

- Added `constrain()` as an explicit safety clamp alongside the buzzer limit check.
- Documented the active-LOW external pull-up wiring implied by the original comments and `== LOW` checks, so the circuit matches the code.

