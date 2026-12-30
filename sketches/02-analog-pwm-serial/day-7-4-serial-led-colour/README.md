# 16. Pick an LED Colour by Serial Command

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Day_7.4_LED_and_Serial_Monitor/Day_7.4_LED_and_Serial_Monitor.ino` · Day 7.4 · Difficulty **2/5**

## What it does

Type 'Red', 'Blue' or 'Yellow' in Serial Monitor to light the matching LED and turn the others off.

## What you learn

String.trim, if / else if chain, case-insensitive comparison, digitalWrite

## Hardware required

- Arduino UNO (or compatible)
- 3 LEDs (red, blue, yellow), 3 × 220 Ω resistors

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `2` | Red LED (anode via 220 Ω) | Cathode to GND |
| `7` | Blue LED (anode via 220 Ω) | Cathode to GND |
| `12` | Yellow LED (anode via 220 Ω) | Cathode to GND |

![Wiring diagram for Pick an LED Colour by Serial Command](wiring.png)

> Vector source: [`wiring.svg`](wiring.svg) (identical sheet, scales without blurring) · Machine-readable pin/netlist data: [`wiring.json`](wiring.json) — usable to rebuild the circuit in free tools such as Wokwi, Tinkercad Circuits or Fritzing (see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

> Schematic not rendering? [Open the full schematic index](https://qabellox.github.io/arduino-zero-to-hero/schematics.html) — all 71 sheets drawn inline on one page.

### Step-by-step hookup

1. Connect each LED cathode to GND and anode via 220 Ω to pins 2, 7 and 12.
2. Send a colour name in Serial Monitor; invalid input prints 'Please Try Again'.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-7-4-serial-led-colour.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — accepts Red/red, Blue/blue, Yellow/yellow.



## Polishing notes (changes from the original sketch)

- Documented `.trim()` (removes the newline sent by Serial Monitor) and explicit mutual exclusion of LEDs.

