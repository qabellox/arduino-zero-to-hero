# 59. LED Matrix Custom Bitmaps (Smiley & Heart)

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 5 — Embedded Graphics & Games
> Original source: `Day_26_LED_Trial/Day_26_LED_Trial.ino` · Day 26 · Difficulty **2/5**

## What it does

Alternates a smiley face and a heart bitmap on the built-in matrix every 500 ms, showing how 8×12 monochrome frames are packed into three 32-bit words.

## What you learn

bit-packed frame, uint32_t bitmap, loadFrame, frame animation

## Hardware required

- Arduino UNO R4 WiFi
- No extra parts — the 8×12 LED matrix is built into the board

## Libraries

`Arduino_LED_Matrix (built-in on R4)`
Headers in code: `Arduino_LED_Matrix.h`

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `On-board` | 8×12 LED matrix | Built-in 8×12 LED matrix (no external wiring) |

![Wiring diagram for LED Matrix Custom Bitmaps (Smiley & Heart)](wiring.png)

> Vector source: [`wiring.svg`](wiring.svg) (identical sheet, scales without blurring) · Machine-readable pin/netlist data: [`wiring.json`](wiring.json) — usable to rebuild the circuit in free tools such as Wokwi, Tinkercad Circuits or Fritzing (see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

> Schematic not rendering? [Open the full schematic index](https://qabellox.github.io/arduino-zero-to-hero/schematics.html) — all 71 sheets drawn inline on one page.

### Step-by-step hookup

1. No wiring — upload to an Arduino UNO R4 WiFi.
2. Each frame is `const uint32_t[3]`: 3 × 32 bits = 96 bits, enough for 8×12 = 96 LEDs.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-26-led-matrix-bitmaps.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO R4 WiFi** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 115200 baud initialised (no required input).



## Polishing notes (changes from the original sketch)

- Documented the 96-bit = 8×12 frame packing and added comments for each bitmap.

