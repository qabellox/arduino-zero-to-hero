# 24. Two-Speed Active Buzzer Pulses

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Day_9.3_Changing_Tone_of_Active_Buzzer/Day_9.3_Changing_Tone_of_Active_Buzzer.ino` · Day 9.3 · Difficulty **2/5**

## What it does

Alternates 100 fast pulses (1 ms) and 100 slower pulses (2 ms) on an active buzzer to vary the click/pulse rate.

## What you learn

active buzzer, for loop, pulse rate, delay

## Hardware required

- Arduino UNO (or compatible)
- Active buzzer

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `8` | Active buzzer (+) | − to GND |

### Step-by-step hookup

1. Active buzzer + to pin 8, − to GND.
2. Compare the brisk and slower pulse trains; note this is rate modulation, not true frequency synthesis.

> **Safety:** power motors, WS2812 strips and high-current loads from an external supply sized for the load, never from an Arduino I/O pin. Tie all grounds together (Arduino GND ↔ external supply GND). Double-check polarity before powering.

## Upload & run

1. Open `day-9-3-active-buzzer-two-rates.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. If `secrets.h` is present, copy `secrets.example.h` → `secrets.h` and fill in your own WiFi credentials. **Never commit real credentials.**
4. Compile and upload, then open Serial Monitor.

**Serial Monitor:** No Serial output.



## Polishing notes (changes from the original sketch)

- Documented why an active buzzer cannot produce arbitrary musical pitches — see Day_9.4 and Day_9.5 for passive-buzzer tone generation.

