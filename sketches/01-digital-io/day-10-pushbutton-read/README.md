# 02. Reading a Push Button over Serial

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 1 — Digital I/O & Decisions
> Original source: `Day_10_Pushbuttons_with_LED/Day_10_Pushbuttons_with_LED.ino` · Day 10 · Difficulty **1/5**

## What it does

Reads a digital button every 500 ms, prints 0/1 to Serial Monitor and mirrors the state on an LED.

## What you learn

digitalRead, Serial.begin, Serial.println, INPUT vs pull-down resistor

## Hardware required

- Arduino UNO (or compatible)
- Push button, 10 kΩ external pull-down resistor, LED, 220 Ω resistor

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `2` | Push button signal | Button to 5 V; 10 kΩ resistor from pin 2 to GND (external pull-down) |
| `8` | LED (anode via 220 Ω) | Cathode to GND |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/01-digital-io/day-10-pushbutton-read/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-10-pushbutton-read).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Connect one side of the button to 5 V and the other to pin 2.
2. Add a 10 kΩ pull-down resistor from pin 2 to GND so the input is LOW when the button is open.
3. Connect LED anode through 220 Ω to pin 8, cathode to GND.
4. Open Serial Monitor at 9600 baud; unpressed reads `0`, pressed reads `1`.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-10-pushbutton-read.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — prints the raw digital state (`0` or `1`) every 500 ms.



## Polishing notes (changes from the original sketch)

- Added header and pin documentation; kept the external pull-down wiring intact (pinMode is INPUT).

