# Stage 2 — Analog Input, PWM & Serial

> Part of [Arduino Zero to Hero](../../README.md) · Difficulty **1–3** · Estimated **~10 h**
> Full course order and concept ladder: [ROADMAP.md](../../ROADMAP.md)

## What this stage teaches

ADC, voltage dividers, PWM dimming, for/while loops, String parsing, functions, arrays, active/passive buzzers, LDR.

**Prerequisites:** Stage 1 (digitalRead / digitalWrite).
**Milestone build:** Light-to-pitch theremin (`day-9-9-photo-buzzer-smoothed`) and grades sorter (`day-29-grades-calculator`)

Every project folder below contains a `README.md` with the exact pin map, step-by-step hardware hookup, libraries, Serial Monitor usage and the fixes made to the original sketch — plus `wiring.svg` (schematic source), `wiring.png` (the same sheet as an image that previews anywhere), `wiring.json` (netlist) and the polished `.ino` code.

All 71 sheets are also collected on one rendered page: [https://qabellox.github.io/arduino-zero-to-hero/schematics.html](https://qabellox.github.io/arduino-zero-to-hero/schematics.html).

## Projects in this stage (25)

| # | Project (wiring + explanation) | Code | Original | Board | Difficulty |
|---|---|---|---|---|---|
| 08 | [Potentiometer Voltage Readout & Threshold Alarm](day-4-potentiometer-voltage-alarm/README.md) | [day-4-potentiometer-voltage-alarm/day-4-potentiometer-voltage-alarm.ino](day-4-potentiometer-voltage-alarm/day-4-potentiometer-voltage-alarm.ino) | Day 4 | Arduino UNO (or compatible) | 1/5 |
| 09 | [PWM Dimmable LED with a Potentiometer](day-5-pwm-dimmable-led/README.md) | [day-5-pwm-dimmable-led/day-5-pwm-dimmable-led.ino](day-5-pwm-dimmable-led/day-5-pwm-dimmable-led.ino) | Day 5 | Arduino UNO (or compatible) | 1/5 |
| 10 | [For-Loop LED Blink Patterns](day-6-led-blink-patterns/README.md) | [day-6-led-blink-patterns/day-6-led-blink-patterns.ino](day-6-led-blink-patterns/day-6-led-blink-patterns.ino) | Day 6 | Arduino UNO (or compatible) | 1/5 |
| 11 | [For Loop Counter on Serial Monitor](day-6-1-for-loop-counter/README.md) | [day-6-1-for-loop-counter/day-6-1-for-loop-counter.ino](day-6-1-for-loop-counter/day-6-1-for-loop-counter.ino) | Day 6.1 | Arduino UNO (or compatible) | 1/5 |
| 12 | [While Loop Light Gate with Potentiometer](day-6-2-while-loop-threshold/README.md) | [day-6-2-while-loop-threshold/day-6-2-while-loop-threshold.ino](day-6-2-while-loop-threshold/day-6-2-while-loop-threshold.ino) | Day 6.2 | Arduino UNO (or compatible) | 2/5 |
| 13 | [Blink LED N Times from Serial Input](day-7-serial-blink-count/README.md) | [day-7-serial-blink-count/day-7-serial-blink-count.ino](day-7-serial-blink-count/day-7-serial-blink-count.ino) | Day 7 | Arduino UNO (or compatible) | 1/5 |
| 14 | [Circle Area Calculator over Serial](day-7-2-circle-area/README.md) | [day-7-2-circle-area/day-7-2-circle-area.ino](day-7-2-circle-area/day-7-2-circle-area.ino) | Day 7.2 | Arduino UNO (or compatible) | 1/5 |
| 15 | [Read a Name from Serial Monitor](day-7-3-serial-name/README.md) | [day-7-3-serial-name/day-7-3-serial-name.ino](day-7-3-serial-name/day-7-3-serial-name.ino) | Day 7.3 | Arduino UNO (or compatible) | 1/5 |
| 16 | [Pick an LED Colour by Serial Command](day-7-4-serial-led-colour/README.md) | [day-7-4-serial-led-colour/day-7-4-serial-led-colour.ino](day-7-4-serial-led-colour/day-7-4-serial-led-colour.ino) | Day 7.4 | Arduino UNO (or compatible) | 2/5 |
| 17 | [Serial-Controlled RGB LED (12 Colours)](day-8-serial-rgb-led/README.md) | [day-8-serial-rgb-led/day-8-serial-rgb-led.ino](day-8-serial-rgb-led/day-8-serial-rgb-led.ino) | Day 8 | Arduino UNO (or compatible) | 2/5 |
| 18 | [Dimmable LED Split into Functions](day-30-dimmable-led-functions/README.md) | [day-30-dimmable-led-functions/day-30-dimmable-led-functions.ino](day-30-dimmable-led-functions/day-30-dimmable-led-functions.ino) | Day 30 | Arduino UNO (or compatible) | 2/5 |
| 19 | [Grades Calculator (Arrays & Sorting)](day-29-grades-calculator/README.md) | [day-29-grades-calculator/day-29-grades-calculator.ino](day-29-grades-calculator/day-29-grades-calculator.ino) | Day 29 | Arduino UNO (or compatible) | 3/5 |
| 20 | [Serial-Triggered Active Buzzer](day-9-active-buzzer-input/README.md) | [day-9-active-buzzer-input/day-9-active-buzzer-input.ino](day-9-active-buzzer-input/day-9-active-buzzer-input.ino) | Day 9 | Arduino UNO (or compatible) | 1/5 |
| 21 | [Passive Buzzer First Beep](day-9-3-passive-buzzer-basic/README.md) | [day-9-3-passive-buzzer-basic/day-9-3-passive-buzzer-basic.ino](day-9-3-passive-buzzer-basic/day-9-3-passive-buzzer-basic.ino) | Day 9.3 | Arduino UNO (or compatible) | 1/5 |
| 22 | [Passive Buzzer Pulse Experiment](passive-buzzer-standalone/README.md) | [passive-buzzer-standalone/passive-buzzer-standalone.ino](passive-buzzer-standalone/passive-buzzer-standalone.ino) | Standalone experiment | Arduino UNO (or compatible) | 1/5 |
| 23 | [Potentiometer Threshold Alarm (Active Buzzer)](day-9-2-active-buzzer-pot/README.md) | [day-9-2-active-buzzer-pot/day-9-2-active-buzzer-pot.ino](day-9-2-active-buzzer-pot/day-9-2-active-buzzer-pot.ino) | Day 9.2 | Arduino UNO (or compatible) | 1/5 |
| 24 | [Two-Speed Active Buzzer Pulses](day-9-3-active-buzzer-two-rates/README.md) | [day-9-3-active-buzzer-two-rates/day-9-3-active-buzzer-two-rates.ino](day-9-3-active-buzzer-two-rates/day-9-3-active-buzzer-two-rates.ino) | Day 9.3 | Arduino UNO (or compatible) | 2/5 |
| 25 | [Manual Square-Wave Pitch with Potentiometer](day-9-4-passive-buzzer-manual-tone/README.md) | [day-9-4-passive-buzzer-manual-tone/day-9-4-passive-buzzer-manual-tone.ino](day-9-4-passive-buzzer-manual-tone/day-9-4-passive-buzzer-manual-tone.ino) | Day 9.4 | Arduino UNO (or compatible) | 2/5 |
| 26 | [Potentiometer Pitch with tone()](day-9-5-passive-buzzer-tone-fn/README.md) | [day-9-5-passive-buzzer-tone-fn/day-9-5-passive-buzzer-tone-fn.ino](day-9-5-passive-buzzer-tone-fn/day-9-5-passive-buzzer-tone-fn.ino) | Day 9.5 | Arduino UNO (or compatible) | 2/5 |
| 27 | [Reading a Photoresistor (LDR)](day-9-6-photoresistor-read/README.md) | [day-9-6-photoresistor-read/day-9-6-photoresistor-read.ino](day-9-6-photoresistor-read/day-9-6-photoresistor-read.ino) | Day 9.6 | Arduino UNO (or compatible) | 1/5 |
| 28 | [Light-Activated RGB Night Light](day-9-7-ldr-rgb-nightlight/README.md) | [day-9-7-ldr-rgb-nightlight/day-9-7-ldr-rgb-nightlight.ino](day-9-7-ldr-rgb-nightlight/day-9-7-ldr-rgb-nightlight.ino) | Day 9.7 | Arduino UNO (or compatible) | 2/5 |
| 29 | [Light-Controlled Buzzer Pulse](day-9-8-ldr-buzzer-pulse/README.md) | [day-9-8-ldr-buzzer-pulse/day-9-8-ldr-buzzer-pulse.ino](day-9-8-ldr-buzzer-pulse/day-9-8-ldr-buzzer-pulse.ino) | Day 9.8 | Arduino UNO (or compatible) | 2/5 |
| 30 | [Light-to-Pitch Theremin (Change Filter)](day-9-9-photo-buzzer-smoothed/README.md) | [day-9-9-photo-buzzer-smoothed/day-9-9-photo-buzzer-smoothed.ino](day-9-9-photo-buzzer-smoothed/day-9-9-photo-buzzer-smoothed.ino) | Day 9.9 | Arduino UNO (or compatible) | 3/5 |
| 31 | [Light-Controlled Bell (Timed Tone)](day-9-9-9-photo-bell/README.md) | [day-9-9-9-photo-bell/day-9-9-9-photo-bell.ino](day-9-9-9-photo-bell/day-9-9-9-photo-bell.ino) | Day 9.9.9 | Arduino UNO (or compatible) | 2/5 |
| 32 | [Serial Frequency Genie (Function with Return)](day-31-1-passive-buzzer-serial-freq/README.md) | [day-31-1-passive-buzzer-serial-freq/day-31-1-passive-buzzer-serial-freq.ino](day-31-1-passive-buzzer-serial-freq/day-31-1-passive-buzzer-serial-freq.ino) | Day 31.1 | Arduino UNO (or compatible) | 2/5 |

## Common rules

- Never power motors, servos or LED strips from an Arduino I/O pin — use an external supply and tie all grounds together. See [WIRING_GUIDE.md](../../WIRING_GUIDE.md).
- Install libraries via **Tools → Manage Libraries…** (list in [LIBRARIES.md](../../LIBRARIES.md)); no third-party libraries are vendored.
- Never commit `secrets.h`; use `secrets.example.h` where present.
