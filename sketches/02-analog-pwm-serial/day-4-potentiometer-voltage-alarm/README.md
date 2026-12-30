# 08. Potentiometer Voltage Readout & Threshold Alarm

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Day_4_Potentiometer,if statemant.ino/Day_4_Potentiometer.ino/Day_4_Potentiometer.ino.ino` · Day 4 · Difficulty **1/5**

## What it does

Converts the potentiometer's 10-bit ADC reading into voltage (0–5 V); above 4 V it sounds the buzzer and blinks a red LED.

## What you learn

analogRead, ADC 0–1023 → 0–5 V, if / else, Serial.print

## Hardware required

- Arduino UNO (or compatible)
- 10 kΩ potentiometer, LED, 220 Ω resistor, breadboard, jumper wires, active buzzer

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `A0` | 10 kΩ potentiometer wiper | Outer legs to 5 V and GND |
| `9` | Red LED (anode via 220 Ω) | Cathode to GND |
| `8` | Active buzzer (+) | − to GND |

![Wiring diagram for Potentiometer Voltage Readout & Threshold Alarm](wiring.png)

> Vector source: [`wiring.svg`](wiring.svg) (identical sheet, scales without blurring) · Machine-readable pin/netlist data: [`wiring.json`](wiring.json) — usable to rebuild the circuit in free tools such as Wokwi, Tinkercad Circuits or Fritzing (see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

> Schematic not rendering? [Open the full schematic index](https://qabellox.github.io/arduino-zero-to-hero/schematics.html) — all 71 sheets drawn inline on one page.

### Step-by-step hookup

1. Wire potentiometer outer legs to 5 V and GND; wiper to A0.
2. LED anode via 220 Ω to pin 9; cathode to GND. Active buzzer + to pin 8, − to GND.
3. Open Serial Monitor at 9600 baud and turn the knob past 4.00 V to trigger the alarm.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-4-potentiometer-voltage-alarm.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — open the Serial Monitor to watch the output.

**Expected result:** 'The potentiometer voltage is X.XX' streams continuously; above 4 V the buzzer turns on and the LED blinks.

## Polishing notes (changes from the original sketch)

- Changed the analog pin and raw ADC reading from `float` to `int` — they are integer values.
- Added comments for the 5/1023 ADC conversion and the 4 V threshold.

