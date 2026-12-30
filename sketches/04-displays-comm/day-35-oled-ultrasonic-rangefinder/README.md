# 55. OLED Ultrasonic Rangefinder (cm & inches)

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 4 — Displays & Serial Protocols
> Original source: `Day_35_Ultrasonic_Sensor/Day_35_Ultrasonic_Sensor.ino` · Day 35 · Difficulty **3/5**

## What it does

A button toggles continuous distance measurement; the OLED shows the range in centimetres and inches or a standby screen.

## What you learn

HC-SR04, button edge toggle, state flag, cm ↔ inches, OLED UI

## Hardware required

- Arduino UNO (or compatible)
- HC-SR04, 128×64 SSD1306 I2C OLED, push button

## Libraries

`Adafruit GFX Library`, `Adafruit SSD1306`
Headers in code: `SPI.h`, `Wire.h`, `Adafruit_GFX.h`, `Adafruit_SSD1306.h`

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `A4` | OLED SDA (I2C) | SSD1306 VCC → 5 V (or 3.3 V per module), GND → GND |
| `A5` | OLED SCL (I2C) | On UNO R4 WiFi use SDA/SCL pins (A4/A5 work on UNO) |
| `3` | HC-SR04 Trig | HC-SR04 VCC → 5 V, GND → GND |
| `4` | HC-SR04 Echo | — |
| `12` | Measurement toggle button | Other side to GND (INPUT_PULLUP) |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/04-displays-comm/day-35-oled-ultrasonic-rangefinder/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-35-oled-ultrasonic-rangefinder).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Wire the SSD1306 as in Day 34 (SDA A4, SCL A5, address 0x3C).
2. Trig → pin 3, Echo → pin 4, button between pin 12 and GND.
3. Press the button to toggle between 'READY TO MEASURE' and live cm/inch readings.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-35-oled-ultrasonic-rangefinder.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — prints 'Measuring STARTED' / 'Measuring STOPPED'.



## Polishing notes (changes from the original sketch)

- Added comments explaining `measuring` as a toggle flag updated on the falling button edge (`LOW && oldVal == HIGH`).
- Gave `pulseIn()` a 30 ms timeout (`ECHO_TIMEOUT_US`) instead of the 1 s default, and made a missing echo render as “Out of range” rather than `-0.00 cm`.
- Checked `oled.begin()`: a missing panel now prints the reason and blinks the on-board LED instead of silently drawing into a buffer that is never displayed.
- Replaced the unconditional 10 Hz `clearDisplay()`/`display()` cycle with a state struct plus a change check, so the OLED is only repainted when the screen content actually changes.
