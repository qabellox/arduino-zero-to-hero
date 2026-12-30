# 43. 74HC595 Shift Register 8-LED Chaser

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 3 — Actuators, Motors & Sensors
> Original source: `Day_17_Shift_Register/Day_17_Shift_Register.ino` · Day 17 · Difficulty **3/5**

## What it does

Shifts 8 single-bit patterns through a 74HC595 using only 3 Arduino pins to run an 8-LED chaser.

## What you learn

serial-in parallel-out, shiftOut(), bit masks, latch/clock/data, pins expansion

## Hardware required

- Arduino UNO (or compatible)
- 74HC595 shift register, 8 LEDs, 8 × 220 Ω resistors, 0.1 µF decoupling capacitor

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `11` | 74HC595 RCLK (latch) | Pin 12 of IC |
| `9` | 74HC595 SRCLK (clock) | Pin 11 of IC |
| `12` | 74HC595 SER (data) | Pin 14 of IC |
| `74HC595 Q0–Q7` | 8 LEDs via 220 Ω | Each output to an LED anode; cathodes to GND |
| `74HC595 VCC/GND` | 5 V / GND | Pin 16 → 5 V, pin 8 → GND, pin 13 (OE) → GND, pin 10 (SRCLR) → 5 V |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/03-actuators-sensors/day-17-shift-register-8-led/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-17-shift-register-8-led).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. 74HC595 pin 16 → 5 V, pin 8 → GND, pin 13 (OE) → GND, pin 10 (SRCLR) → 5 V; add 0.1 µF across VCC/GND.
2. SER (14) → pin 12, SRCLK (11) → pin 9, RCLK (12) → pin 11.
3. Connect Q0–Q7 each through 220 Ω to an LED anode; all cathodes to GND.
4. Each pattern is latched low→high, so the LEDs chase one at a time every 750 ms.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-17-shift-register-8-led.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** No Serial output (the original only called `Serial.print(9600)` in setup).



## Polishing notes (changes from the original sketch)

- Fixed `Serial.print(9600)` → `Serial.begin(9600)` in `setup()`.
- Fixed `LED8 = 0b000010000` (9-bit literal truncated to `0b00010000`, identical to LED7) → `0b00001000` so all 8 LEDs light in sequence.
- Added the 74HC595 control-pin wiring (OE, SRCLR) that the original sketch omitted.

