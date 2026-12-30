# 03. Push Button as a Toggle Switch (Edge Detection)

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 1 — Digital I/O & Decisions
> Original source: `Day_10.1_PushButton_as_a_Toggle_Switch/Day_10.1_PushButton_as_a_Toggle_Switch.ino` · Day 10.1 · Difficulty **2/5**

## What it does

Detects a button release (LOW→HIGH transition) by remembering the previous reading, toggling the LED ON/OFF like a light switch.

## What you learn

edge detection, state memory, debounce delay, INPUT_PULLUP, toggle latch

## Hardware required

- Arduino UNO (or compatible)
- Push button, LED, 220 Ω resistor

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `2` | Push button | Other side to GND (internal pull-up enabled) |
| `8` | Red LED (anode via 220 Ω) | Cathode to GND |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/01-digital-io/day-10-1-toggle-switch/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-10-1-toggle-switch).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Connect the LED anode through a 220 Ω resistor to pin 8 and cathode to GND.
2. Wire the button between pin 2 and GND. The sketch uses `INPUT_PULLUP`, so no external resistor is needed.
3. Press and release: the LED changes state once per release, not continuously while held.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-10-1-toggle-switch.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — reserved for debugging; no required input.



## Polishing notes (changes from the original sketch)

- Switched `INPUT` to `INPUT_PULLUP` so the circuit works without an external resistor and the pin never floats.
- Documented the LOW→HIGH (release) edge detection and `buttonOld` state variable.

