# 62. AI Ping Pong — 5-Level Game with OLED HUD

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 5 — Embedded Graphics & Games
> Original source: `Day_28.1_AI_Ping_Pong/Day_28.1_AI_Ping_Pong.ino` · Day 28.1 · Difficulty **5/5**

## What it does

The largest original sketch (~600 lines): a 5-level AI Ping Pong game on the LED matrix with an OLED score HUD, countdowns, pause, zigzag and speed-boost effects, and sound cues.

## What you learn

AI opponent, state machine, millis() debouncing, 5 difficulty levels, OLED HUD, graceful sensor fallback, special effects

## Hardware required

- Arduino UNO R4 WiFi
- 128×64 SSD1306 I2C OLED, 4 push buttons, passive buzzer

## Libraries

`ArduinoGraphics (built-in on R4)`, `Arduino_LED_Matrix (built-in on R4)`, `Adafruit GFX Library`, `Adafruit SSD1306`
Headers in code: `ArduinoGraphics.h`, `Arduino_LED_Matrix.h`, `Wire.h`, `Adafruit_GFX.h`, `Adafruit_SSD1306.h`

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `SDA` | SSD1306 OLED SDA | OLED VCC → 5 V, GND → GND |
| `SCL` | SSD1306 OLED SCL | R4 WiFi uses the dedicated SDA/SCL pins for I2C (address 0x3C/0x3D) |
| `8` | Up button | Other side to GND (INPUT_PULLUP) |
| `7` | Down button | Other side to GND (INPUT_PULLUP) |
| `5` | YES / Pause button | Other side to GND (INPUT_PULLUP) |
| `4` | NO / Pause button | Other side to GND (INPUT_PULLUP) |
| `6` | Passive buzzer (+) | − to GND |
| `On-board` | 8×12 LED matrix | Built-in 8×12 LED matrix (no external wiring) |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/05-matrix-games/day-28-1-ai-ping-pong-oled/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-28-1-ai-ping-pong-oled).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Wire the SSD1306 OLED to the R4 WiFi's SDA/SCL pins and 5 V/GND; the sketch probes both I2C addresses 0x3C and 0x3D.
2. Buttons: 8 (up), 7 (down), 5 (YES/pause), 4 (NO/pause), each between its pin and GND.
3. Passive buzzer + to pin 6, − to GND.
4. Press any button to start; win 11 points to advance a level (up to level 5); YES/NO confirm restart or next level. If no OLED is found the game still runs on the matrix with an error beep.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-28-1-ai-ping-pong-oled.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO R4 WiFi** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — prints 'SSD1306 OLED not found!' if the optional display is missing.

**Expected result:** Countdown → live match with OLED score/level/effects HUD → 'YOU WIN!' / 'GAME OVER' prompts and a victory fanfare after level 5.

## Polishing notes (changes from the original sketch)

- Added `randomSeed(analogRead(A0))` so the AI imperfection, ball direction and special effects vary between power-ons (without it, `random()` repeats the same sequence every reset).
- Documented `oledFound` graceful fallback, `millis()`-based button debounce (`debounceDelay = 150`), the 5 AI difficulty levels and the score-triggered zigzag / speed-boost effects.
- The nested `Arduino/` copy differs only by two blank lines; archived in `variants/`.

## Previous / alternate version

The nested `Arduino/` copy is byte-identical apart from two blank lines (14,597 vs 14,594 bytes); archived as `variants/day28-ai-ping-pong-whitespace-variant.ino`.

