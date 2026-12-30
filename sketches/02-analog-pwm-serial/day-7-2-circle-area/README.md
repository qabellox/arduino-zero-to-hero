# 14. Circle Area Calculator over Serial

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Day_7.2_Area_of_Circle_on_Serial_Monitor/Day_7.2_Area_of_Circle_on_Serial_Monitor.ino` · Day 7.2 · Difficulty **1/5**

## What it does

Reads a radius from Serial Monitor and prints π × r² using float arithmetic.

## What you learn

Serial.parseFloat, float arithmetic, String messages

## Hardware required

- Arduino UNO (or compatible)
- USB cable only

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| — | — | No external electrical connections |

### Step-by-step hookup

1. No external hardware required.

> **Safety:** power motors, WS2812 strips and high-current loads from an external supply sized for the load, never from an Arduino I/O pin. Tie all grounds together (Arduino GND ↔ external supply GND). Double-check polarity before powering.

## Upload & run

1. Open `day-7-2-circle-area.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. If `secrets.h` is present, copy `secrets.example.h` → `secrets.h` and fill in your own WiFi credentials. **Never commit real credentials.**
4. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — interactive prompts and live readings. — enter a radius, read the computed area.

'The Area of Your Circle is ...' followed by a separator line.

## Polishing notes (changes from the original sketch)

- Fixed the typo 'Cirlce' → 'Circle' in the prompt string.
- Documented `String` literals and `parseFloat()`.

