# Stage 4 — Displays & Serial Protocols

> Part of [Arduino Zero to Hero](../../README.md) · Difficulty **2–5** · Estimated **~10 h**
> Full course order and concept ladder: [ROADMAP.md](../../ROADMAP.md)

## What this stage teaches

4-bit HD44780 LCD, NEC IR remote, I2C SSD1306 OLED graphics, HC-SR04 ultrasonic, BMP085 pressure and barometric altimeter.

**Prerequisites:** Stages 1–3; read [WIRING_GUIDE.md](../../WIRING_GUIDE.md) for I2C and common ground.
**Milestone build:** Sweeping radar + Processing plot (`day-23-radar-processing`) and altimeter (`day-37-barometric-altimeter`)

Every project folder below contains a `README.md` with the exact pin map, step-by-step hardware hookup, libraries, Serial Monitor usage and the fixes made to the original sketch — plus `wiring.svg` (schematic source), `wiring.png` (raster preview), `wiring.json` (netlist), the polished `.ino` code, and a live interactive page for the circuit.

Every project also has its own page — press the buttons, trace a net, drag a part —
at `https://qabellox.github.io/arduino-zero-to-hero/sketches/<stage>/<project>/`
(the **Schematic** column above), and all 71 sheets are collected on one page:
[schematics.html](https://qabellox.github.io/arduino-zero-to-hero/schematics.html).

## Projects in this stage (9)

| # | Project (wiring + explanation) | Schematic | Code | Original | Board | Difficulty |
|---|---|---|---|---|---|---|
| 49 | [First 16×2 LCD Message](day-18-lcd-hello/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/04-displays-comm/day-18-lcd-hello/) | [day-18-lcd-hello/day-18-lcd-hello.ino](day-18-lcd-hello/day-18-lcd-hello.ino) | Day 18 | Arduino UNO (or compatible) | 2/5 |
| 50 | [Serial Calculator with LCD Output](day-19-lcd-calculator/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/04-displays-comm/day-19-lcd-calculator/) | [day-19-lcd-calculator/day-19-lcd-calculator.ino](day-19-lcd-calculator/day-19-lcd-calculator.ino) | Day 19 | Arduino UNO (or compatible) | 3/5 |
| 51 | [IR Remote Button Decoder](day-22-ir-remote-decoder/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/04-displays-comm/day-22-ir-remote-decoder/) | [day-22-ir-remote-decoder/day-22-ir-remote-decoder.ino](day-22-ir-remote-decoder/day-22-ir-remote-decoder.ino) | Day 22 | Arduino UNO (or compatible) | 2/5 |
| 52 | [IR Remote Motor Controller](day-23-ir-remote-motor/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/04-displays-comm/day-23-ir-remote-motor/) | [day-23-ir-remote-motor/day-23-ir-remote-motor.ino](day-23-ir-remote-motor/day-23-ir-remote-motor.ino) | Day 23 | Arduino UNO (or compatible) | 3/5 |
| 53 | [Sweeping Ultrasonic Radar + Processing Plot](day-23-radar-processing/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/04-displays-comm/day-23-radar-processing/) | [day-23-radar-processing/day-23-radar-processing.ino](day-23-radar-processing/day-23-radar-processing.ino) | Day 23 | Arduino UNO (or compatible) | 4/5 |
| 54 | [SSD1306 OLED Graphics Toolkit](day-34-oled-graphics-primitives/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/04-displays-comm/day-34-oled-graphics-primitives/) | [day-34-oled-graphics-primitives/day-34-oled-graphics-primitives.ino](day-34-oled-graphics-primitives/day-34-oled-graphics-primitives.ino) | Day 34 | Arduino UNO (or compatible) | 3/5 |
| 55 | [OLED Ultrasonic Rangefinder (cm & inches)](day-35-oled-ultrasonic-rangefinder/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/04-displays-comm/day-35-oled-ultrasonic-rangefinder/) | [day-35-oled-ultrasonic-rangefinder/day-35-oled-ultrasonic-rangefinder.ino](day-35-oled-ultrasonic-rangefinder/day-35-oled-ultrasonic-rangefinder.ino) | Day 35 | Arduino UNO (or compatible) | 3/5 |
| 56 | [BMP085 Pressure & Temperature on OLED](day-36-bmp085-oled-weather/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/04-displays-comm/day-36-bmp085-oled-weather/) | [day-36-bmp085-oled-weather/day-36-bmp085-oled-weather.ino](day-36-bmp085-oled-weather/day-36-bmp085-oled-weather.ino) | Day 36 | Arduino UNO (or compatible) | 3/5 |
| 57 | [Barometric Altimeter with Exponential Smoothing](day-37-barometric-altimeter/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/04-displays-comm/day-37-barometric-altimeter/) | [day-37-barometric-altimeter/day-37-barometric-altimeter.ino](day-37-barometric-altimeter/day-37-barometric-altimeter.ino) | Day 37 | Arduino UNO (or compatible) | 5/5 |

## Common rules

- Never power motors, servos or LED strips from an Arduino I/O pin — use an external supply and tie all grounds together. See [WIRING_GUIDE.md](../../WIRING_GUIDE.md).
- Install libraries via **Tools → Manage Libraries…** (list in [LIBRARIES.md](../../LIBRARIES.md)); no third-party libraries are vendored.
- Never commit `secrets.h`; use `secrets.example.h` where present.
