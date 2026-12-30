# 06. Button Without an External Resistor (INPUT_PULLUP)

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 1 — Digital I/O & Decisions
> Original source: `Push_Buttons_without_Resistor/Push_Buttons_without_Resistor.ino` · Standalone experiment · Difficulty **1/5**

## What it does

Demonstrates reading a button wired with just two wires by enabling the AVR internal pull-up resistor; prints the active-low state.

## What you learn

floating input, internal pull-up, active-low wiring

## Hardware required

- Arduino UNO (or compatible)
- Push button only

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `2` | Push button | Other side to GND (INPUT_PULLUP) |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/01-digital-io/push-buttons-no-resistor/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#push-buttons-no-resistor).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Connect one side of the push button to pin 2 and the other side to GND. No resistor needed.
2. Unpressed reads `1` (HIGH via the internal pull-up); pressed reads `0` (LOW to GND).

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `push-buttons-no-resistor.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — prints `Your Button is 1` / `Your Button is 0` every 500 ms.



## Polishing notes (changes from the original sketch)

- Replaced `INPUT` + `digitalWrite(LOW)` (which leaves the pin floating) with `INPUT_PULLUP`.
- With active-low wiring, unpressed = `1` and pressed = `0`; documented in the pin map.

