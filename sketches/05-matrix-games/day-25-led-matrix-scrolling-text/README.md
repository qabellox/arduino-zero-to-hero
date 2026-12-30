# 58. LED Matrix Scrolling Name Banner

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 5 — Embedded Graphics & Games
> Original source: `Day_25_LED_Matrix/Day_25_LED_Matrix.ino` · Day 25 · Difficulty **2/5**

## What it does

Scrolls 'My Name is Qabello' in red across the UNO R4 WiFi's built-in 8×12 LED matrix.

## What you learn

Arduino_LED_Matrix, ArduinoGraphics, Font_5x7, textScrollSpeed, RGB text colour

## Hardware required

- Arduino UNO R4 WiFi
- No extra parts — the 8×12 LED matrix is built into the board

## Libraries

`Arduino_LED_Matrix (built-in on R4)`, `ArduinoGraphics (built-in on R4)`
Headers in code: `Arduino_LED_Matrix.h`, `ArduinoGraphics.h`

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `On-board` | 8×12 LED matrix | Built-in 8×12 LED matrix (no external wiring) |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/05-matrix-games/day-25-led-matrix-scrolling-text/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-25-led-matrix-scrolling-text).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. No wiring: select **Tools → Board → Arduino UNO R4 WiFi** and upload.
2. Edit the `text` string to display your own name; `beginText(0, 1, 255, 0, 0)` sets red RGB (255,0,0).
3. An alternate version that adds a heart bitmap and 'Welcome to Qabeel's Pharmacy' is preserved in `variants/`.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-25-led-matrix-scrolling-text.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO R4 WiFi** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud initialised (no required input).



## Polishing notes (changes from the original sketch)

- Added comments on `beginDraw()` / `endDraw()` and the RGB arguments of `beginText()`.
- Documented the nested-replica variant so the iteration history is visible.

## Previous / alternate version

An earlier copy in the nested `Arduino/` folder uses the same scrolling API with `text = "  Welcome to Qabeel's Pharmacy "` plus a heart frame. It is archived as `variants/day25-pharmacy-scrolling-variant.ino`.

