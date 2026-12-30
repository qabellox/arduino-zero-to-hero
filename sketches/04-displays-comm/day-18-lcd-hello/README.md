# 49. First 16×2 LCD Message

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 4 — Displays & Serial Protocols
> Original source: `Day_18_LCD_Screen/Day_18_LCD_Screen.ino` · Day 18 · Difficulty **2/5**

## What it does

Initialises a 16×2 character LCD in 4-bit mode and prints 'I Love You' on the top row.

## What you learn

LiquidCrystal, 4-bit parallel LCD, lcd.begin, setCursor / print

## Hardware required

- Arduino UNO (or compatible)
- 16×2 HD44780 LCD, 10 kΩ contrast pot, 220 Ω backlight resistor

## Libraries

`LiquidCrystal (built-in)`
Headers in code: `LiquidCrystal.h`

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `7` | LCD RS | LCD VSS → GND, VDD → 5 V |
| `8` | LCD E | LCD V0 → 10 kΩ contrast potentiometer wiper |
| `9` | LCD D4 | LCD LED+ via 220 Ω to 5 V, LED− to GND |
| `10` | LCD D5 | HD44780 in 4-bit mode |
| `11` | LCD D6 | — |
| `12` | LCD D7 | — |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/04-displays-comm/day-18-lcd-hello/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-18-lcd-hello).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Connect LCD VSS → GND, VDD → 5 V, V0 → wiper of a 10 kΩ potentiometer between 5 V and GND (adjust for contrast).
2. Wire RS → 7, E → 8, D4 → 9, D5 → 10, D6 → 11, D7 → 12; backlight LED+ via 220 Ω to 5 V, LED− to GND.
3. The sketch calls `lcd.begin(16, 2)` and continuously prints the message at cursor (0,0).

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-18-lcd-hello.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload.

**Serial Monitor:** No Serial output — display goes to the LCD.



## Polishing notes (changes from the original sketch)

- Added the full HD44780 wiring (contrast pot and backlight resistor) that the original sketch only documented in pin variables.

