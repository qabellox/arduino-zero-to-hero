# 09. PWM Dimmable LED with a Potentiometer

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 2 — Analog Input, PWM & Serial
> Original source: `Day_5_Dimmable_LED/Day_5_Dimmable_LED.ino` · Day 5 · Difficulty **1/5**

## What it does

Maps the potentiometer's 0–1023 reading onto PWM 0–255 to dim a red LED smoothly.

## What you learn

PWM, analogWrite, scaling 1023 → 255, analogRead

## Hardware required

- Arduino UNO (or compatible)
- 10 kΩ potentiometer, LED, 220 Ω resistor, breadboard, jumper wires

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `A0` | Potentiometer wiper | Outer legs to 5 V and GND |
| `9` | Red LED (anode via 220 Ω) | PWM pin; cathode to GND |

![Wiring diagram for PWM Dimmable LED with a Potentiometer](wiring.png)

> Vector source: [`wiring.svg`](wiring.svg) (identical sheet, scales without blurring) · Machine-readable pin/netlist data: [`wiring.json`](wiring.json) — usable to rebuild the circuit in free tools such as Wokwi, Tinkercad Circuits or Fritzing (see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

> Schematic not rendering? [Open the full schematic index](https://qabellox.github.io/arduino-zero-to-hero/schematics.html) — all 71 sheets drawn inline on one page.

### Step-by-step hookup

1. Potentiometer outer legs to 5 V / GND, wiper to A0.
2. LED anode via 220 Ω to PWM pin 9, cathode to GND.
3. Turn the knob: the printed brightness value goes from 0 to 255 and the LED follows.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-5-pwm-dimmable-led.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — prints the computed PWM value once per second.



## Polishing notes (changes from the original sketch)

- Removed `pinMode(pinVal, OUTPUT)`: `pinVal` is an uninitialized `float` brightness value, not a pin. Calling `pinMode` on it corrupted pin 0.
- Documented the 255/1023 scaling that converts ADC resolution to 8-bit PWM.
- Declared `pinMode(redPin, OUTPUT)` in `setup()` instead — the pin that is actually driven now gets the mode it needs.
