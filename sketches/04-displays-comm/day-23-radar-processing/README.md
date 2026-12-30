# 53. Sweeping Ultrasonic Radar + Processing Plot

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 4 — Displays & Serial Protocols
> Original source: `Day_23_Radar/Day_23_Radar.ino` · Day 23 · Difficulty **4/5**

## What it does

Sweeps a servo from 15° to 165° while measuring distance with an HC-SR04, triggers an LED/buzzer below 20 cm, and streams `angle,distance.` to the Processing radar visualizers.

## What you learn

HC-SR04 pulseIn, Servo sweep, distance formula, CSV serial protocol, tone() alarm

## Hardware required

- Arduino UNO (or compatible)
- HC-SR04 ultrasonic sensor, hobby servo, passive buzzer, LED, external 5 V servo supply

## Libraries

`Servo (built-in)`
Headers in code: `Servo.h`

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `10` | HC-SR04 Trig | HC-SR04 VCC → 5 V, GND → GND |
| `11` | HC-SR04 Echo | Echo is 5 V on classic HC-SR04 (level-shift for 3.3 V boards) |
| `12` | Servo signal | External 5 V; common GND |
| `7` | Passive buzzer (+) | − to GND |
| `8` | Alarm LED (via 220 Ω) | Cathode to GND |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/04-displays-comm/day-23-radar-processing/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-23-radar-processing).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. HC-SR04: VCC → 5 V, GND → GND, Trig → pin 10, Echo → pin 11.
2. Servo signal → pin 12; power from external 5 V with common GND.
3. Buzzer + → pin 7, − → GND; LED anode via 220 Ω → pin 8, cathode → GND.
4. Upload, close Serial Monitor, then open `visualizers/Radar_Processing_Visual.pde` in Processing and set the COM port to see the live sweep.

> **Safety:** power motors, WS2812 strips and high-current loads from an external supply sized for the load, never from an Arduino I/O pin. Tie all grounds together (Arduino GND ↔ external supply GND). Double-check polarity before powering.

## Upload & run

1. Open `day-23-radar-processing.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — emits `<angle>,<distance>.` packets terminated by `.` for the Processing visualizers in `visualizers/`.

**Expected result:** Objects closer than 20 cm light the LED and trigger a 1 kHz tone; the Processing window draws red blips on a green radar sweep.

## Polishing notes (changes from the original sketch)

- Documented the `duration * 0.034 / 2` speed-of-sound calculation and the `.`-terminated serial protocol shared with both Processing visualizers.

