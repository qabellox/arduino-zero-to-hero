# 12. While Loop Light Gate with Potentiometer

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Day_6.2_While_Loop/Day_6.2_While_Loop.ino` · Day 6.2 · Difficulty **2/5**

## What it does

Holds the red LED ON inside a `while` loop as long as the potentiometer reads above 1000; turns it off once below.

## What you learn

while loop, blocking loop, analog threshold, real-time sampling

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
| `7` | Red LED (anode via 220 Ω) | Cathode to GND |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/02-analog-pwm-serial/day-6-2-while-loop-threshold/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-6-2-while-loop-threshold).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Potentiometer wiper to A0, outer legs to 5 V / GND.
2. LED anode via 220 Ω to pin 7, cathode to GND.
3. Turn above 1000 to enter the blocking `while` loop; lower the knob to exit and turn the LED off.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-6-2-while-loop-threshold.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — streams the live ADC value.



## Polishing notes (changes from the original sketch)

- Documented that the `while` loop deliberately blocks `loop()` until the threshold is crossed — good for learning, and the reason non-blocking `millis()` timing is introduced later.

