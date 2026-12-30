# 18. Dimmable LED Split into Functions

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Day_30_Dimmable_LED_With_Functions/Day_30_Dimmable_LED_With_Functions.ino` · Day 30 · Difficulty **2/5**

## What it does

Refactors the classic potentiometer dimmer into three single-purpose functions: readPot(), findBright(), emitLight().

## What you learn

function decomposition, parameters, return values, map(), separation of concerns

## Hardware required

- Arduino UNO (or compatible)
- 10 kΩ potentiometer, LED, 220 Ω resistor, breadboard, jumper wires

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `A0` | Potentiometer wiper | Outer legs to 5 V and GND |
| `9` | Red LED (anode via 220 Ω) | PWM pin; cathode to GND |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/02-analog-pwm-serial/day-30-dimmable-led-functions/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-30-dimmable-led-functions).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Potentiometer wiper to A0, outer legs to 5 V / GND.
2. LED anode via 220 Ω to PWM pin 9, cathode to GND.
3. Turn the knob; raw ADC values print at 9600 baud while brightness is mapped 0–1023 → 0–255.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-30-dimmable-led-functions.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — prints the raw potentiometer reading.



## Polishing notes (changes from the original sketch)

- Added comments describing each function's input, output and responsibility as the first modular-code example.
- Declared `pinMode(redPin, OUTPUT)` in `setup()`: the refactor had moved every pin-mode call out of the sketch, so the PWM pin was never configured.
