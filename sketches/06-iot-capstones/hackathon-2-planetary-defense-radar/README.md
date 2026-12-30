# 70. Hackathon 2 — Planetary Defense Radar

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 6 — IoT, Touch & Capstone Projects
> Original source: `Hackathon-2/Hackathon-2.ino` · Hackathon 2 · Difficulty **5/5**

## What it does

Combines a sweeping ultrasonic radar with a defensive stepper turret: any object ≤15 cm triggers a 180° stepper sweep forward and back.

## What you learn

sensor fusion, HC-SR04, Servo sweep, 28BYJ-48 stepper, threshold trigger, modular functions

## Hardware required

- Arduino UNO (or compatible)
- HC-SR04, hobby servo, 28BYJ-48 + ULN2003, external 5 V supplies

## Libraries

`Servo (built-in)`, `Stepper (built-in)`
Headers in code: `Servo.h`, `Stepper.h`

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `9` | HC-SR04 Trig | HC-SR04 VCC → 5 V, GND → GND |
| `8` | HC-SR04 Echo | — |
| `10` | Radar servo signal | External 5 V; common GND |
| `2` | ULN2003 IN1 | Defense stepper; external 5 V |
| `4` | ULN2003 IN2 | — |
| `3` | ULN2003 IN3 | — |
| `5` | ULN2003 IN4 | Common GND with Arduino |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/06-iot-capstones/hackathon-2-planetary-defense-radar/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#hackathon-2-planetary-defense-radar).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. HC-SR04: VCC → 5 V, GND → GND, Trig → 9, Echo → 8.
2. Radar servo signal → pin 10; power servo and ULN2003 from external 5 V supplies with all grounds joined to Arduino GND.
3. ULN2003 IN1..IN4 → pins 2, 4, 3, 5 in that exact order (`Stepper defenseStepper(2048, 2, 4, 3, 5)`).
4. Streams `angle,distance.` to Serial at 9600 baud so `visualizers/Radar_Processing_Visual.pde` can plot it.

> **Safety:** power motors, WS2812 strips and high-current loads from an external supply sized for the load, never from an Arduino I/O pin. Tie all grounds together (Arduino GND ↔ external supply GND). Double-check polarity before powering.

## Upload & run

1. Open `hackathon-2-planetary-defense-radar.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — prints `angle,distance.` sweep data plus '⚠️ Meteor detected!' / 'Defense complete ✅' events.



## Polishing notes (changes from the original sketch)

- Removed the stray semicolon after `void activateDefense()`.
- Documented the non-standard ULN2003 pin order (2, 4, 3, 5) and the shared `.`-terminated protocol with the Processing radar visualizer.

