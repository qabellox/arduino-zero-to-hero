# 23. Potentiometer Threshold Alarm (Active Buzzer)

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Day_9.2_Active_Buzzer_with_Potentiometer/Day_9.2_Active_Buzzer_with_Potentiometer.ino` · Day 9.2 · Difficulty **1/5**

## What it does

Sounds an active buzzer whenever the potentiometer reading exceeds 1000 and prints the live ADC value.

## What you learn

analogRead, if / else, threshold = 1000, active buzzer

## Hardware required

- Arduino UNO (or compatible)
- 10 kΩ potentiometer, active buzzer

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `A0` | Potentiometer wiper | Outer legs to 5 V and GND |
| `8` | Active buzzer (+) | − to GND |

### Step-by-step hookup

1. Potentiometer wiper to A0, outer legs to 5 V / GND.
2. Active buzzer + to pin 8, − to GND. Turn the knob past ~4.9 V to trigger.

> **Safety:** power motors, WS2812 strips and high-current loads from an external supply sized for the load, never from an Arduino I/O pin. Tie all grounds together (Arduino GND ↔ external supply GND). Double-check polarity before powering.

## Upload & run

1. Open `day-9-2-active-buzzer-pot.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. If `secrets.h` is present, copy `secrets.example.h` → `secrets.h` and fill in your own WiFi credentials. **Never commit real credentials.**
4. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — interactive prompts and live readings. — prints the raw A0 reading.



## Polishing notes (changes from the original sketch)

- Added comments on the threshold and the difference from passive-buzzer pitch control.

