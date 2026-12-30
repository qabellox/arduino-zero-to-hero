# Stage 5 — Embedded Graphics & Games

> Part of [Arduino Zero to Hero](../../README.md) · Difficulty **2–5** · Estimated **~8 h**
> Full course order and concept ladder: [ROADMAP.md](../../ROADMAP.md)

## What this stage teaches

Arduino UNO R4 WiFi 8×12 LED matrix, packed bitmaps, frame buffers, Pong, 5-level AI opponent with OLED HUD.

**Prerequisites:** An **Arduino UNO R4 WiFi** board (built-in matrix / touch); Stages 1–4 logic.
**Milestone build:** 5-level AI Ping Pong (`day-28-1-ai-ping-pong-oled`, 615 lines)

Every project folder below contains a `README.md` with the exact pin map, step-by-step hardware hookup, libraries, Serial Monitor usage and the fixes made to the original sketch — plus `wiring.svg` (schematic source), `wiring.png` (raster preview), `wiring.json` (netlist), the polished `.ino` code, and a live interactive page for the circuit.

Every project also has its own page — press the buttons, trace a net, drag a part —
at `https://qabellox.github.io/arduino-zero-to-hero/sketches/<stage>/<project>/`
(the **Schematic** column above), and all 71 sheets are collected on one page:
[schematics.html](https://qabellox.github.io/arduino-zero-to-hero/schematics.html).

## Projects in this stage (5)

| # | Project (wiring + explanation) | Schematic | Code | Original | Board | Difficulty |
|---|---|---|---|---|---|---|
| 58 | [LED Matrix Scrolling Name Banner](day-25-led-matrix-scrolling-text/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/05-matrix-games/day-25-led-matrix-scrolling-text/) | [day-25-led-matrix-scrolling-text/day-25-led-matrix-scrolling-text.ino](day-25-led-matrix-scrolling-text/day-25-led-matrix-scrolling-text.ino) | Day 25 | Arduino UNO R4 WiFi | 2/5 |
| 59 | [LED Matrix Custom Bitmaps (Smiley & Heart)](day-26-led-matrix-bitmaps/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/05-matrix-games/day-26-led-matrix-bitmaps/) | [day-26-led-matrix-bitmaps/day-26-led-matrix-bitmaps.ino](day-26-led-matrix-bitmaps/day-26-led-matrix-bitmaps.ino) | Day 26 | Arduino UNO R4 WiFi | 2/5 |
| 60 | [Bouncing Ball Frame-Buffer Animation](day-27-bouncing-ball/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/05-matrix-games/day-27-bouncing-ball/) | [day-27-bouncing-ball/day-27-bouncing-ball.ino](day-27-bouncing-ball/day-27-bouncing-ball.ino) | Day 27 | Arduino UNO R4 WiFi | 3/5 |
| 61 | [Pong on the LED Matrix (2 Buttons + Buzzer)](day-28-pong-game/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/05-matrix-games/day-28-pong-game/) | [day-28-pong-game/day-28-pong-game.ino](day-28-pong-game/day-28-pong-game.ino) | Day 28 | Arduino UNO R4 WiFi | 4/5 |
| 62 | [AI Ping Pong — 5-Level Game with OLED HUD](day-28-1-ai-ping-pong-oled/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/05-matrix-games/day-28-1-ai-ping-pong-oled/) | [day-28-1-ai-ping-pong-oled/day-28-1-ai-ping-pong-oled.ino](day-28-1-ai-ping-pong-oled/day-28-1-ai-ping-pong-oled.ino) | Day 28.1 | Arduino UNO R4 WiFi | 5/5 |

## Common rules

- Never power motors, servos or LED strips from an Arduino I/O pin — use an external supply and tie all grounds together. See [WIRING_GUIDE.md](../../WIRING_GUIDE.md).
- Install libraries via **Tools → Manage Libraries…** (list in [LIBRARIES.md](../../LIBRARIES.md)); no third-party libraries are vendored.
- Never commit `secrets.h`; use `secrets.example.h` where present.
