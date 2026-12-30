# 11. For Loop Counter on Serial Monitor

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Day_6.1_For Loops/Day_6.1_For Loops.ino` · Day 6.1 · Difficulty **1/5**

## What it does

Counts from 1 to 10 on the Serial Monitor using a `for` loop, then prints a blank line and repeats.

## What you learn

for loop, loop variable, Serial.println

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

1. No external hardware — just connect the board by USB and open Serial Monitor.

> **Safety:** power motors, WS2812 strips and high-current loads from an external supply sized for the load, never from an Arduino I/O pin. Tie all grounds together (Arduino GND ↔ external supply GND). Double-check polarity before powering.

## Upload & run

1. Open `day-6-1-for-loop-counter.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. If `secrets.h` is present, copy `secrets.example.h` → `secrets.h` and fill in your own WiFi credentials. **Never commit real credentials.**
4. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — interactive prompts and live readings. Prints 1…10 followed by an empty line each cycle.



## Polishing notes (changes from the original sketch)

- Added explanatory comments; no logic change.

