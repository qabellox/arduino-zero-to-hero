# 71. Hackathon — Asteroid Impact Simulator

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 6 — IoT, Touch & Capstone Projects
> Original source: `Hackathon-Arduino-simulation/Hackathon-Arduino-simulation.ino` · Hackathon · Difficulty **5/5**

## What it does

Two potentiometers set asteroid size (10–2000 m) and velocity (5–120 km/s); energy drives a green→yellow→red 16-LED strip, buzzer alerts and an OLED impact report.

## What you learn

multi-sensor UI, smoothRead averaging, map / pow intensity curve, WS2812 colour ramp, OLED dashboard, tone alerts

## Hardware required

- Arduino UNO (or compatible)
- 128×64 SSD1306 OLED, 16-pixel WS2812/NeoPixel strip, 2 potentiometers, push button, passive buzzer, external 5 V for the strip

## Libraries

`Adafruit GFX Library`, `Adafruit SSD1306`, `Adafruit NeoPixel`
Headers in code: `Wire.h`, `Adafruit_GFX.h`, `Adafruit_SSD1306.h`, `Adafruit_NeoPixel.h`

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `SDA` | SSD1306 OLED SDA | OLED VCC → 5 V, GND → GND |
| `SCL` | SSD1306 OLED SCL | I2C address 0x3C (0x3D fallback) |
| `6` | WS2812 strip DIN | Strip VCC to external 5 V, GND to Arduino GND; 330 Ω on data line, 1000 µF across strip power |
| `2` | Passive buzzer (+) | − to GND |
| `3` | Land / Ocean toggle button | Other side to GND (INPUT_PULLUP) |
| `A0` | Size potentiometer wiper | Outer legs to 5 V and GND |
| `A1` | Velocity potentiometer wiper | Outer legs to 5 V and GND |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/06-iot-capstones/hackathon-asteroid-impact-sim/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#hackathon-asteroid-impact-sim).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Wire SSD1306 OLED to A4/A5 (SDA/SCL on UNO) and 5 V/GND; address 0x3C with 0x3D fallback.
2. WS2812 strip DIN → pin 6 via 330 Ω; power strip from external 5 V, tie GND to Arduino GND and add 1000 µF across strip power/GND.
3. Buzzer + → pin 2, − → GND; button between pin 3 and GND; size pot wiper → A0, velocity pot wiper → A1 (outer legs to 5 V/GND).
4. Turn the pots to change impact energy; press the button to toggle Land/Ocean mode.

> **Safety:** power motors, WS2812 strips and high-current loads from an external supply sized for the load, never from an Arduino I/O pin. Tie all grounds together (Arduino GND ↔ external supply GND). Double-check polarity before powering.

## Upload & run

1. Open `hackathon-asteroid-impact-sim.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — prints size, velocity, energy, intensity % and Land/Ocean mode.

**Expected result:** OLED shows 'Minor Impact', '⚠️ Significant' or '🌋 Catastrophic!'; the 16-LED strip ramps green→red and the buzzer switches between 600/900 Hz (land) and 1000/1500 Hz (ocean).

## Polishing notes (changes from the original sketch)

- Documented `smoothRead()` (10-sample moving average), the `pow(intensity, 0.7)` gamma curve, and the `energy = size × velocity × 5` model.
- Added the WS2812 power/capacitor/decoupling safety notes and OLED I2C wiring that the original sketch omitted.

