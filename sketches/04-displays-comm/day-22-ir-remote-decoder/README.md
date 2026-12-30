# 51. IR Remote Button Decoder

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 4 — Displays & Serial Protocols
> Original source: `Day_22_IR_Sensor/Day_22_IR_Sensor.ino` · Day 22 · Difficulty **2/5**

## What it does

Decodes NEC remote commands on pin 4 and prints the button name (ONE…NINE, ZERO, OFF, MUTE, VOL±) over Serial.

## What you learn

IRremote.hpp, NEC command codes, IrReceiver.decode / resume, if / else chain

## Hardware required

- Arduino UNO (or compatible)
- VS1838B / TSOP38238 IR receiver, standard NEC TV remote

## Libraries

`IRremote by Armin Joachimsmeyer`
Headers in code: `IRremote.hpp`

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `4` | IR Receiver OUT | IR VCC → 5 V, GND → GND (add 100 Ω in series with VCC and 10 kΩ pull-up if required by module) |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/04-displays-comm/day-22-ir-remote-decoder/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-22-ir-remote-decoder).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. IR receiver: VCC → 5 V, GND → GND, OUT → pin 4.
2. Open Serial Monitor at 9600 baud and press remote buttons; note the 14 hardcoded NEC hex commands (0xC, 0x18, 0x5E, …).
3. If your remote uses different codes, uncomment the two commented `Serial.print` lines to discover them.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-22-ir-remote-decoder.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — prints the decoded button name.



## Polishing notes (changes from the original sketch)

- Documented `IrReceiver.resume()` (required after every decode) and how to discover codes for a different remote.

