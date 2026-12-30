# 68. Touch Rainbow with Smooth Fade-Out

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 6 — IoT, Touch & Capstone Projects
> Original source: `Day_44_Faded_HUE_LED/Day_44_Faded_HUE_LED.ino` · Day 44 · Difficulty **4/5**

## What it does

Fades the built-in rainbow in quickly on touch (+20 per frame) and slowly out (−2 per frame) 5 seconds after the last touch, slowing the hue rotation as it fades.

## What you learn

fade in / fade out, millis() state timer, brightness slew rate, NeoPixel HSV

## Hardware required

- Arduino UNO R4 WiFi
- No extra parts — uses the built-in NeoPixel (pin 48) and the T2 touch pad

## Libraries

`Adafruit NeoPixel`
Headers in code: `Adafruit_NeoPixel.h`

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `48` | Built-in NeoPixel data | On-board RGB LED |
| `T2` | Built-in capacitive touch pad | Touch threshold > 20000 |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/06-iot-capstones/day-44-r4-touch-fade-rainbow/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-44-r4-touch-fade-rainbow).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. No external wiring — upload to an Arduino UNO R4 WiFi.
2. Touch T2 repeatedly to hold full brightness; let go and watch the 5-second hold followed by a gradual fade-out.

> **Safety:** power motors, WS2812 strips and high-current loads from an external supply sized for the load, never from an Arduino I/O pin. Tie all grounds together (Arduino GND ↔ external supply GND). Double-check polarity before powering.

## Upload & run

1. Open `day-44-r4-touch-fade-rainbow.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO R4 WiFi** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 115200 baud — prints brightness and whether the rainbow is active.



## Polishing notes (changes from the original sketch)

- Documented the asymmetric slew rates (fast +20 fade-in, slow −2 fade-out) and how `isFadingOut` halves the hue increment for a calm wind-down.

