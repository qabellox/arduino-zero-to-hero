# 67. Touch-Activated RGB Hue Cycle (No Library)

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 6 — IoT, Touch & Capstone Projects
> Original source: `Day_43_RGB_Hue/Day_43_RGB_Hue.ino` · Day 43 · Difficulty **3/5**

## What it does

Generates a 768-step red→green→blue→red colour wheel on the hardware-PWM pins 9/10/11 while T2 is touched; no NeoPixel library needed.

## What you learn

manual RGB colour wheel, PWM, touchRead, modulo counter

## Hardware required

- Arduino UNO R4 WiFi
- External common-cathode RGB LED, 3 × 220 Ω resistors

## Libraries

None beyond the Arduino core

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `9` | RGB red anode (via 220 Ω) | Common cathode to GND |
| `10` | RGB green anode (via 220 Ω) | Common cathode to GND |
| `11` | RGB blue anode (via 220 Ω) | Common cathode to GND |
| `T2` | Capacitive touch pad | Touch threshold > 20000 |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/06-iot-capstones/day-43-r4-touch-rgb-hue/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-43-r4-touch-rgb-hue).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Common-cathode RGB LED: cathode to GND; red via 220 Ω to pin 9, green to 10, blue to 11 (the R4's hardware-PWM pins).
2. Hold a finger on T2 to run the 768-step hue cycle; release to turn all three channels off.
3. Compare with Day 42: this sketch builds the rainbow from raw PWM instead of HSV/NeoPixel library calls.

> **Safety:** power motors, WS2812 strips and high-current loads from an external supply sized for the load, never from an Arduino I/O pin. Tie all grounds together (Arduino GND ↔ external supply GND). Double-check polarity before powering.

## Upload & run

1. Open `day-43-r4-touch-rgb-hue.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO R4 WiFi** and the correct COM/port.
3. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 115200 baud initialised (no required input).



## Polishing notes (changes from the original sketch)

- Moved the LED from pins 15/16/17 (A1/A2/A3) to pins 9/10/11: the UNO R4 WiFi only supports `analogWrite()` PWM on D3, D5, D6, D9, D10 and D11, so the advertised 768-step fade was really on/off on the analog header.
- Replaced the hardcoded `analogWrite(15/16/17, 0)` in the idle branch with the `RED_PIN`/`GREEN_PIN`/`BLUE_PIN` macros, so the pin map only lives in one place.
- Documented the three 256-step segments of the 768-step colour wheel and the `step = (step + 1) % 768` wrap-around.

