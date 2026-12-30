# 29. Light-Controlled Buzzer Pulse

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Day_9.8_Photoresistor_with_Buzzer/Day_9.8_Photoresistor_with_Buzzer.ino` · Day 9.8 · Difficulty **2/5**

## What it does

Turns the light level into a buzzer pulse duration using a linear equation; brighter light shortens the gaps.

## What you learn

LDR, linear mapping, passive buzzer, unsigned delay safety

## Hardware required

- Arduino UNO (or compatible)
- LDR, 10 kΩ resistor, passive buzzer

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `A0` | LDR divider midpoint | 5 V → LDR → A0 → 10 kΩ → GND |
| `8` | Passive buzzer (+) | − to GND |

### Step-by-step hookup

1. Wire the LDR voltage divider to A0 and passive buzzer + to pin 8, − to GND.
2. Cover the LDR and uncover it to hear the buzz cadence change.

> **Safety:** power motors, WS2812 strips and high-current loads from an external supply sized for the load, never from an Arduino I/O pin. Tie all grounds together (Arduino GND ↔ external supply GND). Double-check polarity before powering.

## Upload & run

1. Open `day-9-8-ldr-buzzer-pulse.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. If `secrets.h` is present, copy `secrets.example.h` → `secrets.h` and fill in your own WiFi credentials. **Never commit real credentials.**
4. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — interactive prompts and live readings. — prints the raw light level.



## Polishing notes (changes from the original sketch)

- Clamped `delayT` to 1–1000 ms: for low light readings the original formula produced a negative `int`, which converts to a huge `unsigned long` in `delay()` and locks the buzzer for minutes.
- Documented the linear equation `delayT = (9/550)·lightVal − (9·200/550) + 1`.

