# 57. Barometric Altimeter with Exponential Smoothing

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 4 — Displays & Serial Protocols
> Original source: `Day_37/Day_37.ino` · Day 37 · Difficulty **5/5**

## What it does

Press a button at your starting point to calibrate base pressure, then computes relative altitude in feet with a 95%/5% smoothing filter.

## What you learn

barometric formula, reference pressure, exponential moving average, I2C sensor fusion, OLED UI

## Hardware required

- Arduino UNO (or compatible)
- BMP085/BMP180 sensor, 128×64 SSD1306 OLED, push button

## Libraries

`Adafruit GFX Library`, `Adafruit SSD1306`, `Adafruit BMP085 Library`
Headers in code: `SPI.h`, `Wire.h`, `Adafruit_GFX.h`, `Adafruit_SSD1306.h`, `Adafruit_BMP085.h`

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `A4` | OLED SDA (I2C) | SSD1306 VCC → 5 V (or 3.3 V per module), GND → GND |
| `A5` | OLED SCL (I2C) | On UNO R4 WiFi use SDA/SCL pins (A4/A5 work on UNO) |
| `A4` | BMP085 SDA (shared I2C) | BMP085 VCC → 3.3 V, GND → GND |
| `A5` | BMP085 SCL (shared I2C) | BMP085 I2C address 0x77 |
| `3` | Set-base button | Other side to GND (INPUT_PULLUP) |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/04-displays-comm/day-37-barometric-altimeter/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-37-barometric-altimeter).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Share SDA (A4) and SCL (A5) between the SSD1306 and BMP085; connect a button between pin 3 and GND.
2. Place the unit at your base height and press the button to capture `basePressure`.
3. The OLED shows raw altitude ('Now'), smoothed altitude ('Avg') in feet, and the base pressure in hPa.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-37-barometric-altimeter.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud initialised (no required input).

**Expected result:** First screen prompts 'Place on Base, press button'; after calibration it shows live altitude changes as you go up or down.

## Polishing notes (changes from the original sketch)

- Documented the barometric formula `h = (T0/L)·(1 − (P/P0)^(R·L/(M·g)))` and the `0.95·Height + 0.05·HeightNow` low-pass filter that suppresses pressure jitter.
- Added comments on the Pa→hPa conversion (÷100) and metres→feet conversion (×3.28084).
- `findHeight()` no longer re-reads the sensor internally and ignore its own `p0` argument: it now takes the current pressure and the base pressure and returns 0 for an invalid reference instead of NaN.
- Seeded the exponential moving average with the first real reading — starting from 0 made the averaged altitude begin at 5 % of the truth and take about a minute to converge.
- Checked `BP.begin()` and `oled.begin()`; a missing sensor now prints the reason and flashes the on-board LED instead of showing a blank screen.
