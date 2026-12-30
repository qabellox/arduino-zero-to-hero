# 66. Capacitive-Touch Rainbow on Built-in NeoPixel

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 6 — IoT, Touch & Capstone Projects
> Original source: `Day_42_Built_in_RGB_LED/Day_42_Built_in_RGB_LED.ino` · Day 42 · Difficulty **3/5**

## What it does

Touch the on-board T2 pad to trigger a 10-second HSV rainbow on the built-in NeoPixel (pin 48); it turns off automatically when the timer expires.

## What you learn

touchRead(), Adafruit_NeoPixel, ColorHSV / gamma32, millis() timer, non-blocking timeout

## Hardware required

- Arduino UNO R4 WiFi
- No extra parts — uses the built-in WS2812 RGB LED (pin 48) and the T2 capacitive touch pad

## Libraries

`Adafruit NeoPixel`
Headers in code: `Adafruit_NeoPixel.h`

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `48` | Built-in NeoPixel data | On-board RGB LED on UNO R4 WiFi |
| `T2` | Built-in capacitive touch pad | Touch threshold > 20000 |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/06-iot-capstones/day-42-r4-touch-rainbow-neopixel/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-42-r4-touch-rainbow-neopixel).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. No external wiring — upload to an Arduino UNO R4 WiFi.
2. Touch the board's T2 pad; the rainbow runs for 10 s after the last touch, then turns off.

> **Safety:** power motors, WS2812 strips and high-current loads from an external supply sized for the load, never from an Arduino I/O pin. Tie all grounds together (Arduino GND ↔ external supply GND). Double-check polarity before powering.

## Upload & run

1. Open `day-42-r4-touch-rainbow-neopixel.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO R4 WiFi** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 115200 baud — prints 'Rainbow running...' / 'LED off'.



## Polishing notes (changes from the original sketch)

- Corrected three comments that said 5 seconds while the code used `millis() + 10000` (10 s).
- Documented `gamma32(ColorHSV(hue))` for perceptually smooth hue stepping and the `millis()` timeout pattern.

