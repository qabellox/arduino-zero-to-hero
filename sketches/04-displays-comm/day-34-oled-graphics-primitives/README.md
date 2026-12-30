# 54. SSD1306 OLED Graphics Toolkit

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 4 — Displays & Serial Protocols
> Original source: `Day_34_OLED_Display/Day_34_OLED_Display.ino` · Day 34 · Difficulty **3/5**

## What it does

A guided tour of the SSD1306 128×64 OLED: text, inversion, pixels, lines, rectangles, circles and rings.

## What you learn

I2C / Wire, Adafruit_SSD1306, frame buffer, invertDisplay, drawing primitives

## Hardware required

- Arduino UNO (or compatible)
- 128×64 SSD1306 I2C OLED display

## Libraries

`Adafruit GFX Library`, `Adafruit SSD1306`
Headers in code: `SPI.h`, `Wire.h`, `Adafruit_GFX.h`, `Adafruit_SSD1306.h`

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `A4` | OLED SDA (I2C) | SSD1306 VCC → 5 V (or 3.3 V per module), GND → GND |
| `A5` | OLED SCL (I2C) | On UNO R4 WiFi use SDA/SCL pins (A4/A5 work on UNO) |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/04-displays-comm/day-34-oled-graphics-primitives/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-34-oled-graphics-primitives).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. SSD1306 I2C OLED: VCC → 5 V, GND → GND, SDA → A4, SCL → A5 (address 0x3C).
2. Run the sketch to cycle through 10 one-second graphics demos: 'Hello World!', inversion, pixel, diagonal/crosshair lines, rect, fill, ring and circle.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-34-oled-graphics-primitives.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud initialised (no required input).



## Polishing notes (changes from the original sketch)

- Documented the clear→draw→`display()` frame-buffer workflow and optional SPI include kept from the original.

