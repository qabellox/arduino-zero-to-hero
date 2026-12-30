# 50. Serial Calculator with LCD Output

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 4 — Displays & Serial Protocols
> Original source: `Day_19_LCD_Calculator/Day_19_LCD_Calculator.ino` · Day 19 · Difficulty **3/5**

## What it does

Prompts over Serial for two numbers and an operator (+, −, *, /), then shows the result or an error on a 16×2 LCD.

## What you learn

Serial.parseFloat, String operator, if / else if, divide-by-zero guard, lcd.clear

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

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/04-displays-comm/day-19-lcd-calculator/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-19-lcd-calculator).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Wire the LCD exactly as in Day 18 (RS 7, E 8, D4–D7 → 9–12, contrast pot, backlight resistor).
2. Open Serial Monitor at 9600 baud and send the first number, second number, then `+`, `-`, `*` or `/` when prompted.
3. After showing the answer for 5 seconds the calculator restarts.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-19-lcd-calculator.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — interactive: number, number, operator. Set line ending to 'Newline' or press Send.

**Expected result:** LCD shows 'Answer is <value>', 'Error: Div by 0', or 'Invalid operator'.

## Polishing notes (changes from the original sketch)

- Added comments for each prompt/parse stage and the divide-by-zero and unknown-operator guards.

