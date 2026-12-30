# 19. Grades Calculator (Arrays & Sorting)

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Day_29_Grades_Calculator/Day_29_Grades_Calculator.ino` · Day 29 · Difficulty **3/5**

## What it does

Collects up to 25 grades over Serial, sorts them, then prints average, highest and lowest grade.

## What you learn

float arrays, bubble sort, min / max / average, Serial.parseFloat, input validation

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

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/02-analog-pwm-serial/day-29-grades-calculator/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-29-grades-calculator).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. No external hardware — enter the number of grades (1–25), then each grade in Serial Monitor at 9600 baud.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-29-grades-calculator.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — interactive prompts for count and grades, then the sorted list and statistics.



## Polishing notes (changes from the original sketch)

- Changed the swap temporary `tmp` from `int` to `float` so decimal grades are not truncated.
- Fixed an off-by-one in the bubble sort (`i < numGrades - j - 1`) that read `grades[numGrades]` out of bounds.
- Documented that the sort orders grades descending (highest first).

