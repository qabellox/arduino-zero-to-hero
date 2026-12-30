# 01. Traffic Light with Three Push Buttons

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 1 — Digital I/O & Decisions
> Original source: `Day_1/Day_1.ino` · Day 1 · Difficulty **1/5**

## What it does

Three push buttons each control one LED using the Arduino's internal pull-up resistors: pressing a button reads LOW and lights its LED.

## What you learn

pinMode, digitalWrite, digitalRead, INPUT_PULLUP, if / else

## Hardware required

- Arduino UNO (or compatible)
- 3 LEDs (red, yellow, blue), 3 resistors 220 Ω, 3 push buttons, breadboard, jumper wires

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `13` | Red LED (anode via 220 Ω) | Button 1 controls it |
| `9` | Yellow LED (anode via 220 Ω) | Button 2 controls it |
| `3` | Blue LED (anode via 220 Ω) | Button 3 controls it |
| `2` | Push button 1 | Other side to GND (INPUT_PULLUP) |
| `4` | Push button 2 | Other side to GND (INPUT_PULLUP) |
| `5` | Push button 3 | Other side to GND (INPUT_PULLUP) |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/01-digital-io/day-1-traffic-buttons/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-1-traffic-buttons).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Place the three LEDs on the breadboard. Connect each cathode (short leg, flat side) to GND.
2. Put a 220 Ω resistor in series with each anode (long leg) and connect to pins 13 (red), 9 (yellow) and 3 (blue).
3. Wire one side of each push button to pins 2, 4 and 5 respectively and the opposite side to GND. `INPUT_PULLUP` supplies the pull-up internally, so no extra resistor is needed.
4. Upload the sketch and press each button to light its matching LED.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-1-traffic-buttons.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload.

**Serial Monitor:** No Serial output in this first sketch.

**Expected result:** Pressing button 1 lights red; button 2 lights yellow and turns red off; button 3 lights blue. Releasing the buttons turns their LEDs off.

## Polishing notes (changes from the original sketch)

- Removed the stray semicolon after the final `}` (harmless in C++ but poor style).
- Added the missing `else` branch for button 1 so the red LED turns OFF when released (the original left it latched ON).
- Aligned indentation and added section comments.

