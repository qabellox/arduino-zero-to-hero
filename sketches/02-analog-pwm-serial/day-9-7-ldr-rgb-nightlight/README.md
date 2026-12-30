# 28. Light-Activated RGB Night Light

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Day_9.7_Photoresistors_with_RGB_LED/Day_9.7_Photoresistors_with_RGB_LED.ino` · Day 9.7 · Difficulty **2/5**

## What it does

Turns an RGB LED green when light reading > 200, red when darker — a light-level indicator.

## What you learn

LDR threshold, RGB PWM, if / else if

## Hardware required

- Arduino UNO (or compatible)
- LDR, 10 kΩ resistor, common-cathode RGB LED, 3 × 220 Ω resistors

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `A0` | LDR divider midpoint | 5 V → LDR → A0 → 10 kΩ → GND |
| `8` | RGB red anode (via 220 Ω) | Common cathode to GND |
| `9` | RGB green anode (via 220 Ω) | Common cathode to GND |
| `10` | RGB blue anode (via 220 Ω) | Common cathode to GND |

### Step-by-step hookup

1. Wire the LDR divider as in Day 9.6 (A0).
2. Wire a common-cathode RGB LED: common cathode to GND; red via 220 Ω to pin 8, green to pin 9, blue to pin 10.

> **Safety:** power motors, WS2812 strips and high-current loads from an external supply sized for the load, never from an Arduino I/O pin. Tie all grounds together (Arduino GND ↔ external supply GND). Double-check polarity before powering.

## Upload & run

1. Open `day-9-7-ldr-rgb-nightlight.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. If `secrets.h` is present, copy `secrets.example.h` → `secrets.h` and fill in your own WiFi credentials. **Never commit real credentials.**
4. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — interactive prompts and live readings. — prints the live light reading.



## Polishing notes (changes from the original sketch)

- Documented the 200 threshold and how to calibrate it to your room's lighting.

