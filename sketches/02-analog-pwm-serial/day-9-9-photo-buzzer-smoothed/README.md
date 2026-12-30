# 30. Light-to-Pitch Theremin (Change Filter)

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Day_9.9_Photo_Buzzer_Deepseek/Day_9.9_Photo_Buzzer_Deepseek.ino` · Day 9.9 · Difficulty **3/5**

## What it does

Maps light level to 100–2000 Hz but only calls `tone()` when the frequency changes by more than 50 Hz, avoiding jitter.

## What you learn

map(), tone(), delta threshold, noise filtering, state memory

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

![Wiring diagram for Light-to-Pitch Theremin (Change Filter)](wiring.png)

> Vector source: [`wiring.svg`](wiring.svg) (identical sheet, scales without blurring) · Machine-readable pin/netlist data: [`wiring.json`](wiring.json) — usable to rebuild the circuit in free tools such as Wokwi, Tinkercad Circuits or Fritzing (see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

> Schematic not rendering? [Open the full schematic index](https://qabellox.github.io/arduino-zero-to-hero/schematics.html) — all 71 sheets drawn inline on one page.

### Step-by-step hookup

1. Wire the LDR divider to A0 and passive buzzer + to pin 8, − to GND.
2. Wave your hand over the LDR for a smooth, click-free pitch change.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-9-9-photo-buzzer-smoothed.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — prints `Light: ... | Freq: ...` only when the pitch updates.



## Polishing notes (changes from the original sketch)

- Documented `lastFrequency` and `threshold` as a simple hysteresis/dead-band filter against sensor noise; this is the first 'theremin' build.

