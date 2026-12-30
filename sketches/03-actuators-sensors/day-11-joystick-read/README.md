# 34. Reading a 2-Axis Joystick

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 3 — Actuators, Motors & Sensors
> Original source: `Day_11_Joystick/Day_11_Joystick.ino` · Day 11 · Difficulty **1/5**

## What it does

Streams the joystick's X and Y analog values plus its press state to Serial Monitor.

## What you learn

analogRead (2 axes), digitalRead (button), INPUT_PULLUP, serial logging

## Hardware required

- Arduino UNO (or compatible)
- XY joystick module (VRx, VRy, SW)

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `A0` | Joystick VRx | Joystick 5 V and GND |
| `A1` | Joystick VRy | Joystick 5 V and GND |
| `2` | Joystick SW (button) | Other side to GND (INPUT_PULLUP) |

![Wiring diagram for Reading a 2-Axis Joystick](wiring.png)

> Vector source: [`wiring.svg`](wiring.svg) (identical sheet, scales without blurring) · Machine-readable pin/netlist data: [`wiring.json`](wiring.json) — usable to rebuild the circuit in free tools such as Wokwi, Tinkercad Circuits or Fritzing (see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

> Schematic not rendering? [Open the full schematic index](https://qabellox.github.io/arduino-zero-to-hero/schematics.html) — all 71 sheets drawn inline on one page.

### Step-by-step hookup

1. Connect VRx → A0, VRy → A1, joystick +5V → 5 V, GND → GND.
2. Connect the button pin SW → pin 2 (the other switch side to GND; `INPUT_PULLUP` handles the pull-up).
3. Move the stick and press it; watch X, Y and switch state at 9600 baud (centre ≈ 512).

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-11-joystick-read.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — prints `X Value`, `Y Value` and `Switch State is` every 500 ms.



## Polishing notes (changes from the original sketch)

- Replaced the old `INPUT` + `digitalWrite(HIGH)` pull-up trick with `INPUT_PULLUP`.
- Removed unused `buzzTime2` variable; documented the ~512 centre value.

