# 28. Light-Activated RGB Night Light

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Day_9.7_Photoresistors_with_RGB_LED/Day_9.7_Photoresistors_with_RGB_LED.ino` · Day 9.7 · Difficulty **2/5**

## What it does

Turns an RGB LED green when the light reading is 200 or more, red when darker — a light-level indicator.

## What you learn

LDR threshold, RGB PWM, if / else if

## Hardware required

- Arduino UNO (or compatible)
- LDR, 10 kΩ resistor, common-cathode RGB LED, 3 × 220 Ω resistors

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `A0` | LDR divider midpoint | 5 V → LDR → A0 → 10 kΩ → GND |
| `11` | RGB red anode (via 220 Ω) | Common cathode to GND; pin 11 is PWM-capable |
| `9` | RGB green anode (via 220 Ω) | Common cathode to GND |
| `10` | RGB blue anode (via 220 Ω) | Common cathode to GND |

![Wiring diagram for Light-Activated RGB Night Light](wiring.png)

> Vector source: [`wiring.svg`](wiring.svg) (identical sheet, scales without blurring) · Machine-readable pin/netlist data: [`wiring.json`](wiring.json) — usable to rebuild the circuit in free tools such as Wokwi, Tinkercad Circuits or Fritzing (see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

> Schematic not rendering? [Open the full schematic index](https://qabellox.github.io/arduino-zero-to-hero/schematics.html) — all 71 sheets drawn inline on one page.

### Step-by-step hookup

1. Wire the LDR divider as in Day 9.6 (A0).
2. Wire a common-cathode RGB LED: common cathode to GND; red via 220 Ω to pin **11**, green to pin 9, blue to pin 10.
   Pins 9, 10 and 11 are all PWM-capable on the UNO, so the three channels can be dimmed independently.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-9-7-ldr-rgb-nightlight.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — prints the live LDR reading once per 250 ms.



## Polishing notes (changes from the original sketch)

- Moved the red channel from pin 8 to pin 11: pin 8 has no PWM timer on the ATmega328P, so `analogWrite()` there can only switch fully on or off. The README claimed RGB *PWM*, so the wiring was wrong for the code's intent.
- Replaced the `> 200` / `< 200` pair with `>= 200` / `else`, so a reading of exactly 200 no longer falls through and leaves the previous colour latched.
- Documented the 200 threshold and how to calibrate it to your room's lighting.

