# 61. Pong on the LED Matrix (2 Buttons + Buzzer)

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 5 — Embedded Graphics & Games
> Original source: `Day_28_Pong_Game/Day_28_Pong_Game.ino` · Day 28 · Difficulty **4/5**

## What it does

A complete Pong game on the 8×12 matrix: two buttons move a 2-pixel paddle, a buzzer marks bounces/lives, and 3 lives end the round while tracking high score.

## What you learn

game loop, paddle collision, score & lives, tone() sound effects, frame buffer

## Hardware required

- Arduino UNO R4 WiFi
- 2 push buttons, passive buzzer

## Libraries

`ArduinoGraphics (built-in on R4)`, `Arduino_LED_Matrix (built-in on R4)`
Headers in code: `ArduinoGraphics.h`, `Arduino_LED_Matrix.h`

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `8` | Up button | Other side to GND (INPUT_PULLUP) |
| `7` | Down button | Other side to GND (INPUT_PULLUP) |
| `6` | Passive buzzer (+) | − to GND |
| `On-board` | 8×12 LED matrix | Built-in 8×12 LED matrix (no external wiring) |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/05-matrix-games/day-28-pong-game/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-28-pong-game).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Button 1 between pin 8 and GND (move paddle up); button 2 between pin 7 and GND (move paddle down).
2. Passive buzzer + to pin 6, − to GND.
3. Open Serial Monitor at 9600 baud to read 'Game Over', 'Final Score' and 'Highest Score' after 3 missed balls.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-28-pong-game.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO R4 WiFi** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — prints final and highest score on game over.



## Polishing notes (changes from the original sketch)

- Documented the collision boundaries (`xPos >= 10` for paddle, `xPos > 11` for a miss), 3-life counter and tone frequencies (523/784/330/440 Hz).

