# 21. Passive Buzzer First Beep

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Day 9.3 Passive_Buzzer/Passive_Buzzer.ino` · Day 9.3 · Difficulty **1/5**

## What it does

Generates a 100 Hz square wave on a passive buzzer by alternating HIGH/LOW with 5 ms delays.

## What you learn

passive buzzer, square wave, delayMicroseconds vs delay

## Hardware required

- Arduino UNO (or compatible)
- Passive buzzer

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `8` | Passive buzzer (+) | − to GND |

### Step-by-step hookup

1. Passive buzzer + to pin 8, − to GND (current-limiting 100 Ω resistor optional).
2. The 5 ms HIGH / 5 ms LOW cycle produces a 100 Hz tone.

> **Safety:** power motors, WS2812 strips and high-current loads from an external supply sized for the load, never from an Arduino I/O pin. Tie all grounds together (Arduino GND ↔ external supply GND). Double-check polarity before powering.

## Upload & run

1. Open `day-9-3-passive-buzzer-basic.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. If `secrets.h` is present, copy `secrets.example.h` → `secrets.h` and fill in your own WiFi credentials. **Never commit real credentials.**
4. Compile and upload, then open Serial Monitor.

**Serial Monitor:** No Serial output.



## Polishing notes (changes from the original sketch)

- Documented unused `buzzTime` variable and the frequency = 1 / (2 × half-period) relationship.

