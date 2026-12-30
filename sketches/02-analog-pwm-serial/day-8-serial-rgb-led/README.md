# 17. Serial-Controlled RGB LED (12 Colours)

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Day_8_RGB_LED/Day_8_RGB_LED/Day_8_RGB_LED.ino` · Day 8 · Difficulty **2/5**

## What it does

Type a colour name (red, green, blue, cyan, yellow, magenta, orange, lime green, gold, silver, brown, white, off) and set a common-cathode RGB LED.

## What you learn

RGB colour mixing, PWM, equalsIgnoreCase, String commands

## Hardware required

- Arduino UNO (or compatible)
- Common-cathode RGB LED, 3 × 220 Ω resistors (or 3 × 100 Ω for blue)

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `11` | RGB red anode (via 220 Ω) | Common cathode to GND |
| `9` | RGB green anode (via 220 Ω) | Common cathode to GND |
| `10` | RGB blue anode (via 220 Ω) | Common cathode to GND |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/02-analog-pwm-serial/day-8-serial-rgb-led/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-8-serial-rgb-led).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Common-cathode RGB LED: connect the longest pin (common cathode) to GND.
2. Put a 220 Ω resistor on each colour anode: red → pin 11, green → pin 9, blue → pin 10 (all PWM pins).
3. Send colour names in Serial Monitor at 9600 baud; type 'off' to turn everything off.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-8-serial-rgb-led.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — sends 'What Colour Do You Want?' and accepts the colour list above.



## Polishing notes (changes from the original sketch)

- Moved the red channel from non-PWM pin 8 to PWM pin 11 so all three channels support true `analogWrite()` dimming.
- Documented the common-cathode assumption (a common-anode RGB LED needs inverted PWM values).

