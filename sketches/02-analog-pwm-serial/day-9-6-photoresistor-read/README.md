# 27. Reading a Photoresistor (LDR)

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Day_9.6_Photoresistors/Day_9.6_Photoresistors.ino` · Day 9.6 · Difficulty **1/5**

## What it does

Prints the light-dependent voltage divider reading from A0 every 250 ms.

## What you learn

voltage divider, LDR, analogRead, serial logging

## Hardware required

- Arduino UNO (or compatible)
- Photoresistor (LDR), 10 kΩ resistor

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `A0` | LDR divider midpoint | 5 V → LDR → A0 → 10 kΩ → GND |

### Step-by-step hookup

1. Build a voltage divider: 5 V to one leg of the LDR, the other leg to A0.
2. Connect a 10 kΩ resistor from A0 to GND. More light lowers LDR resistance, raising the reading.

> **Safety:** power motors, WS2812 strips and high-current loads from an external supply sized for the load, never from an Arduino I/O pin. Tie all grounds together (Arduino GND ↔ external supply GND). Double-check polarity before powering.

## Upload & run

1. Open `day-9-6-photoresistor-read.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. If `secrets.h` is present, copy `secrets.example.h` → `secrets.h` and fill in your own WiFi credentials. **Never commit real credentials.**
4. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — interactive prompts and live readings. — prints raw light level 0–1023 every 250 ms.



## Polishing notes (changes from the original sketch)

- Added a voltage-divider wiring diagram in comments; no logic change.

