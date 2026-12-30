# Stage 6 — IoT, Touch & Capstones

> Part of [Arduino Zero to Hero](../../README.md) · Difficulty **3–5** · Estimated **~12 h**
> Full course order and concept ladder: [ROADMAP.md](../../ROADMAP.md)

## What this stage teaches

WiFiS3 UDP control, capacitive touch, HSV/NeoPixel fades, ESP32-CAM web stream, planetary radar and asteroid impact simulators.

**Prerequisites:** Stages 1–5; copy `secrets.example.h` → `secrets.h` locally for any WiFi sketch.
**Milestone build:** ESP32-CAM web streamer (`esp32-cam-web-server`) and Asteroid Impact Simulator (`hackathon-asteroid-impact-sim`)

Every project folder below contains a `README.md` with the exact pin map, step-by-step hardware hookup, libraries, Serial Monitor usage and the fixes made to the original sketch — plus `wiring.svg` (schematic source), `wiring.png` (raster preview), `wiring.json` (netlist), the polished `.ino` code, and a live interactive page for the circuit.

Every project also has its own page — press the buttons, trace a net, drag a part —
at `https://qabellox.github.io/arduino-zero-to-hero/sketches/<stage>/<project>/`
(the **Schematic** column above), and all 71 sheets are collected on one page:
[schematics.html](https://qabellox.github.io/arduino-zero-to-hero/schematics.html).

## Projects in this stage (9)

| # | Project (wiring + explanation) | Schematic | Code | Original | Board | Difficulty |
|---|---|---|---|---|---|---|
| 63 | [WiFi UDP Single-Intensity RGB LED](day-38-wifi-udp-led/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/06-iot-capstones/day-38-wifi-udp-led/) | [day-38-wifi-udp-led/day-38-wifi-udp-led.ino](day-38-wifi-udp-led/day-38-wifi-udp-led.ino) | Day 38 | Arduino UNO R4 WiFi | 4/5 |
| 64 | [WiFi UDP Full RGB LED (r,g,b)](day-39-wifi-udp-rgb/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/06-iot-capstones/day-39-wifi-udp-rgb/) | [day-39-wifi-udp-rgb/day-39-wifi-udp-rgb.ino](day-39-wifi-udp-rgb/day-39-wifi-udp-rgb.ino) | Day 39 | Arduino UNO R4 WiFi | 4/5 |
| 65 | [WiFi UDP RGB LED — Cleaned-Up Revision](day-40-wifi-udp-rgb-clean/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/06-iot-capstones/day-40-wifi-udp-rgb-clean/) | [day-40-wifi-udp-rgb-clean/day-40-wifi-udp-rgb-clean.ino](day-40-wifi-udp-rgb-clean/day-40-wifi-udp-rgb-clean.ino) | Day 40 | Arduino UNO R4 WiFi | 4/5 |
| 66 | [Capacitive-Touch Rainbow on Built-in NeoPixel](day-42-r4-touch-rainbow-neopixel/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/06-iot-capstones/day-42-r4-touch-rainbow-neopixel/) | [day-42-r4-touch-rainbow-neopixel/day-42-r4-touch-rainbow-neopixel.ino](day-42-r4-touch-rainbow-neopixel/day-42-r4-touch-rainbow-neopixel.ino) | Day 42 | Arduino UNO R4 WiFi | 3/5 |
| 67 | [Touch-Activated RGB Hue Cycle (No Library)](day-43-r4-touch-rgb-hue/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/06-iot-capstones/day-43-r4-touch-rgb-hue/) | [day-43-r4-touch-rgb-hue/day-43-r4-touch-rgb-hue.ino](day-43-r4-touch-rgb-hue/day-43-r4-touch-rgb-hue.ino) | Day 43 | Arduino UNO R4 WiFi | 3/5 |
| 68 | [Touch Rainbow with Smooth Fade-Out](day-44-r4-touch-fade-rainbow/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/06-iot-capstones/day-44-r4-touch-fade-rainbow/) | [day-44-r4-touch-fade-rainbow/day-44-r4-touch-fade-rainbow.ino](day-44-r4-touch-fade-rainbow/day-44-r4-touch-fade-rainbow.ino) | Day 44 | Arduino UNO R4 WiFi | 4/5 |
| 69 | [ESP32-CAM WiFi Camera Web Server](esp32-cam-web-server/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/06-iot-capstones/esp32-cam-web-server/) | [esp32-cam-web-server/esp32-cam-web-server.ino](esp32-cam-web-server/esp32-cam-web-server.ino) | ESP32-CAM module | AI-Thinker ESP32-CAM | 5/5 |
| 70 | [Hackathon 2 — Planetary Defense Radar](hackathon-2-planetary-defense-radar/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/06-iot-capstones/hackathon-2-planetary-defense-radar/) | [hackathon-2-planetary-defense-radar/hackathon-2-planetary-defense-radar.ino](hackathon-2-planetary-defense-radar/hackathon-2-planetary-defense-radar.ino) | Hackathon 2 | Arduino UNO (or compatible) | 5/5 |
| 71 | [Hackathon — Asteroid Impact Simulator](hackathon-asteroid-impact-sim/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/06-iot-capstones/hackathon-asteroid-impact-sim/) | [hackathon-asteroid-impact-sim/hackathon-asteroid-impact-sim.ino](hackathon-asteroid-impact-sim/hackathon-asteroid-impact-sim.ino) | Hackathon | Arduino UNO (or compatible) | 5/5 |

## Common rules

- Never power motors, servos or LED strips from an Arduino I/O pin — use an external supply and tie all grounds together. See [WIRING_GUIDE.md](../../WIRING_GUIDE.md).
- Install libraries via **Tools → Manage Libraries…** (list in [LIBRARIES.md](../../LIBRARIES.md)); no third-party libraries are vendored.
- Never commit `secrets.h`; use `secrets.example.h` where present.
