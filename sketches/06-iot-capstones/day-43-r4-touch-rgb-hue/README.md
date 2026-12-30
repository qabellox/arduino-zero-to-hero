# 67. Touch-Activated RGB Hue Cycle (No Library)

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 6 — IoT, Touch & Capstone Projects
> Original source: `Day_43_RGB_Hue/Day_43_RGB_Hue.ino` · Day 43 · Difficulty **3/5**

## What it does

Generates a 768-step red→green→blue→red colour wheel on external PWM pins 15/16/17 while T2 is touched; no NeoPixel library needed.

## What you learn

manual RGB colour wheel, PWM, touchRead, modulo counter

## Hardware required

- Arduino UNO R4 WiFi
- Arduino UNO R4 WiFi, external common-cathode RGB LED, 3 × 220 Ω resistors

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `15` | RGB red anode (via 220 Ω) | Common cathode to GND |
| `16` | RGB green anode (via 220 Ω) | Common cathode to GND |
| `17` | RGB blue anode (via 220 Ω) | Common cathode to GND |
| `T2` | Capacitive touch pad | Touch threshold > 20000 |

![Wiring diagram for Touch-Activated RGB Hue Cycle (No Library)](wiring.svg)

> Machine-readable pin/netlist data: [`wiring.json`](wiring.json) — usable to rebuild the circuit in free tools such as Wokwi, Tinkercad Circuits or Fritzing (see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Common-cathode RGB LED: cathode to GND; red via 220 Ω to pin 15, green to 16, blue to 17.
2. Hold a finger on T2 to run the 768-step hue cycle; release to turn all three channels off.
3. Compare with Day 42: this sketch builds the rainbow from raw PWM instead of HSV/NeoPixel library calls.

> **Safety:** power motors, WS2812 strips and high-current loads from an external supply sized for the load, never from an Arduino I/O pin. Tie all grounds together (Arduino GND ↔ external supply GND). Double-check polarity before powering.

## Upload & run

1. Open `day-43-r4-touch-rgb-hue.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO R4 WiFi** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 115200 baud initialised (no required input).



## Polishing notes (changes from the original sketch)

- Documented the three 256-step segments of the 768-step colour wheel and the `step = (step + 1) % 768` wrap-around.

