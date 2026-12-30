# 56. BMP085 Pressure & Temperature on OLED

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 4 — Displays & Serial Protocols
> Original source: `Day_36_Air_Pressure_Sensor/Day_36_Air_Pressure_Sensor.ino` · Day 36 · Difficulty **3/5**

## What it does

Reads barometric pressure in Pascals and temperature in °C from a BMP085 and displays both on an OLED every second.

## What you learn

BMP085 I2C sensor, Adafruit_BMP085, Pascals, OLED readout

## Hardware required

- Arduino UNO (or compatible)
- BMP085 (or BMP180) I2C sensor breakout, 128×64 SSD1306 OLED

## Libraries

`Adafruit GFX Library`, `Adafruit SSD1306`, `Adafruit BMP085 Library`
Headers in code: `SPI.h`, `Wire.h`, `Adafruit_GFX.h`, `Adafruit_SSD1306.h`, `Adafruit_BMP085.h`

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `A4` | OLED SDA (I2C) | SSD1306 VCC → 5 V (or 3.3 V per module), GND → GND |
| `A5` | OLED SCL (I2C) | On UNO R4 WiFi use SDA/SCL pins (A4/A5 work on UNO) |
| `A4` | BMP085 SDA (shared I2C bus) | BMP085 VCC → 3.3 V (5 V tolerant on many breakouts), GND → GND |
| `A5` | BMP085 SCL (shared I2C bus) | Both I2C devices share SDA/SCL; address 0x77 |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/04-displays-comm/day-36-bmp085-oled-weather/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-36-bmp085-oled-weather).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Wire the SSD1306 and BMP085 in parallel onto the I2C bus: SDA → A4, SCL → A5, common 5 V/GND (use 3.3 V for a bare BMP085).
2. Both devices have distinct I2C addresses (OLED 0x3C, BMP085 0x77), so they coexist.
3. The OLED prints pressure in Pascals and temperature in °C once per second.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-36-bmp085-oled-weather.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud initialised (no required input).



## Polishing notes (changes from the original sketch)

- Documented I2C bus sharing and stored `BMPConnected = BP.begin()` (the original checks connection into a bool but never displays an error — see Day 37 for a refined version).

