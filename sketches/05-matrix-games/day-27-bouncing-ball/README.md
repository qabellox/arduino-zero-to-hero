# 60. Bouncing Ball Frame-Buffer Animation

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 5 — Embedded Graphics & Games
> Original source: `Day_27_Bouncing_Ball/Day_27_Bouncing_Ball.ino` · Day 27 · Difficulty **3/5**

## What it does

Animates a single pixel bouncing around the 8×12 matrix using a 2D byte array cleared and re-rendered each frame.

## What you learn

2D frame buffer, byte frame[8][12], renderBitmap, velocity inversion, edge collision

## Hardware required

- Arduino UNO R4 WiFi
- No extra parts — the 8×12 LED matrix is built into the board

## Libraries

`ArduinoGraphics (built-in on R4)`, `Arduino_LED_Matrix (built-in on R4)`
Headers in code: `ArduinoGraphics.h`, `Arduino_LED_Matrix.h`

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `On-board` | 8×12 LED matrix | Built-in 8×12 LED matrix (no external wiring) |

![Wiring diagram for Bouncing Ball Frame-Buffer Animation](wiring.png)

> Vector source: [`wiring.svg`](wiring.svg) (identical sheet, scales without blurring) · Machine-readable pin/netlist data: [`wiring.json`](wiring.json) — usable to rebuild the circuit in free tools such as Wokwi, Tinkercad Circuits or Fritzing (see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

> Schematic not rendering? [Open the full schematic index](https://qabellox.github.io/arduino-zero-to-hero/schematics.html) — all 71 sheets drawn inline on one page.

### Step-by-step hookup

1. No wiring — upload to an Arduino UNO R4 WiFi.
2. Change `dt = 100` to speed up or slow down the ball; change `deltaX`/`deltaY` for diagonal vs steeper bounces.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-27-bouncing-ball.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO R4 WiFi** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud initialised (no required input).



## Polishing notes (changes from the original sketch)

- Documented the `frame[yPos][xPos]` coordinate order and how edge tests flip the velocity components.

