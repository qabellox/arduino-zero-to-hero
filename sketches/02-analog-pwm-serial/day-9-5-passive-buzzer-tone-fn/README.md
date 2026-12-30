# 26. Potentiometer Pitch with tone()

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Day_9.5_Passive_Buzzer_with_Potentiometer__Deepseek_/Day_9.5_Passive_Buzzer_with_Potentiometer__Deepseek_.ino` · Day 9.5 · Difficulty **2/5**

## What it does

Replaces the hand-rolled square wave with Arduino's `tone()`, mapping the potentiometer to 50–4000 Hz.

## What you learn

tone(), map(), passive buzzer, frequency 50–4000 Hz

## Hardware required

- Arduino UNO (or compatible)
- 10 kΩ potentiometer, passive buzzer

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `A0` | Potentiometer wiper | Outer legs to 5 V and GND |
| `8` | Passive buzzer (+) | − to GND |

### Step-by-step hookup

1. Potentiometer wiper to A0, outer legs to 5 V / GND; passive buzzer + to pin 8, − to GND.
2. Compare the smooth pitch sweep with Day 9.4's manual square wave.

> **Safety:** power motors, WS2812 strips and high-current loads from an external supply sized for the load, never from an Arduino I/O pin. Tie all grounds together (Arduino GND ↔ external supply GND). Double-check polarity before powering.

## Upload & run

1. Open `day-9-5-passive-buzzer-tone-fn.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. If `secrets.h` is present, copy `secrets.example.h` → `secrets.h` and fill in your own WiFi credentials. **Never commit real credentials.**
4. Compile and upload, then open Serial Monitor.

**Serial Monitor:** No Serial output.



## Polishing notes (changes from the original sketch)

- Documented `map()` and the commented-out `noTone()` threshold example.

