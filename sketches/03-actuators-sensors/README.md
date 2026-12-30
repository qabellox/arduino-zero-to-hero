# Stage 3 — Actuators, Motors & Sensors

> Part of [Arduino Zero to Hero](../../README.md) · Difficulty **1–3** · Estimated **~10 h**
> Full course order and concept ladder: [ROADMAP.md](../../ROADMAP.md)

## What this stage teaches

Servos, joystick, H-bridge DC motors, 28BYJ-48 stepper, 74HC595 shift register, DHT11, PIR motion sensor.

**Prerequisites:** Stages 1–2, plus external 5 V supplies for motors/servos.
**Milestone build:** DHT11 weather LCD (`day-20-dht11-lcd-weather`) and 3-state motor (`day-32-dc-motor-3state`)

Every project folder below contains a `README.md` with the exact pin map, step-by-step hardware hookup, libraries, Serial Monitor usage and the fixes made to the original sketch — plus `wiring.svg` (schematic source), `wiring.png` (raster preview), `wiring.json` (netlist), the polished `.ino` code, and a live interactive page for the circuit.

Every project also has its own page — press the buttons, trace a net, drag a part —
at `https://qabellox.github.io/arduino-zero-to-hero/sketches/<stage>/<project>/`
(the **Schematic** column above), and all 71 sheets are collected on one page:
[schematics.html](https://qabellox.github.io/arduino-zero-to-hero/schematics.html).

## Projects in this stage (16)

| # | Project (wiring + explanation) | Schematic | Code | Original | Board | Difficulty |
|---|---|---|---|---|---|---|
| 33 | [Serial-Controlled Servo Angle](day-11-servo-from-serial/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/03-actuators-sensors/day-11-servo-from-serial/) | [day-11-servo-from-serial/day-11-servo-from-serial.ino](day-11-servo-from-serial/day-11-servo-from-serial.ino) | Day 11 | Arduino UNO (or compatible) | 2/5 |
| 34 | [Reading a 2-Axis Joystick](day-11-joystick-read/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/03-actuators-sensors/day-11-joystick-read/) | [day-11-joystick-read/day-11-joystick-read.ino](day-11-joystick-read/day-11-joystick-read.ino) | Day 11 | Arduino UNO (or compatible) | 1/5 |
| 35 | [Light-Tracking Servo (Sun Tracker)](day-11-2-servo-photoresistor/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/03-actuators-sensors/day-11-2-servo-photoresistor/) | [day-11-2-servo-photoresistor/day-11-2-servo-photoresistor.ino](day-11-2-servo-photoresistor/day-11-2-servo-photoresistor.ino) | Day 11.2 | Arduino UNO (or compatible) | 2/5 |
| 36 | [2-Axis Joystick Pan-Tilt with Buzzer](day-11-4-joystick-two-servos/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/03-actuators-sensors/day-11-4-joystick-two-servos/) | [day-11-4-joystick-two-servos/day-11-4-joystick-two-servos.ino](day-11-4-joystick-two-servos/day-11-4-joystick-two-servos.ino) | Day 11.4 | Arduino UNO (or compatible) | 3/5 |
| 37 | [Joystick 4-Direction LED + Button Tone](day-12-joystick-led-directions/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/03-actuators-sensors/day-12-joystick-led-directions/) | [day-12-joystick-led-directions/day-12-joystick-led-directions.ino](day-12-joystick-led-directions/day-12-joystick-led-directions.ino) | Day 12 | Arduino UNO (or compatible) | 3/5 |
| 38 | [28BYJ-48 Stepper One Revolution per Press](day-14-stepper-28byj48/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/03-actuators-sensors/day-14-stepper-28byj48/) | [day-14-stepper-28byj48/day-14-stepper-28byj48.ino](day-14-stepper-28byj48/day-14-stepper-28byj48.ino) | Day 14 | Arduino UNO (or compatible) | 2/5 |
| 39 | [DC Motor Forward at Full Speed](day-15-1-dc-motor-basic/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/03-actuators-sensors/day-15-1-dc-motor-basic/) | [day-15-1-dc-motor-basic/day-15-1-dc-motor-basic.ino](day-15-1-dc-motor-basic/day-15-1-dc-motor-basic.ino) | Day 15 | Arduino UNO (or compatible) | 1/5 |
| 40 | [Two-Button DC Motor Speed & Direction](day-15-2-dc-motor-two-buttons/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/03-actuators-sensors/day-15-2-dc-motor-two-buttons/) | [day-15-2-dc-motor-two-buttons/day-15-2-dc-motor-two-buttons.ino](day-15-2-dc-motor-two-buttons/day-15-2-dc-motor-two-buttons.ino) | Day 15 | Arduino UNO (or compatible) | 3/5 |
| 41 | [Joystick Speed & Direction DC Motor](day-16-1-dc-motor-joystick/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/03-actuators-sensors/day-16-1-dc-motor-joystick/) | [day-16-1-dc-motor-joystick/day-16-1-dc-motor-joystick.ino](day-16-1-dc-motor-joystick/day-16-1-dc-motor-joystick.ino) | Day 16 | Arduino UNO (or compatible) | 3/5 |
| 42 | [Tilt-Switch Safety Cutoff for DC Motor](day-16-2-dc-motor-tilt/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/03-actuators-sensors/day-16-2-dc-motor-tilt/) | [day-16-2-dc-motor-tilt/day-16-2-dc-motor-tilt.ino](day-16-2-dc-motor-tilt/day-16-2-dc-motor-tilt.ino) | Day 16 (variant) | Arduino UNO (or compatible) | 2/5 |
| 43 | [74HC595 Shift Register 8-LED Chaser](day-17-shift-register-8-led/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/03-actuators-sensors/day-17-shift-register-8-led/) | [day-17-shift-register-8-led/day-17-shift-register-8-led.ino](day-17-shift-register-8-led/day-17-shift-register-8-led.ino) | Day 17 | Arduino UNO (or compatible) | 3/5 |
| 44 | [DHT11 Temperature & Humidity on 16×2 LCD](day-20-dht11-lcd-weather/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/03-actuators-sensors/day-20-dht11-lcd-weather/) | [day-20-dht11-lcd-weather/day-20-dht11-lcd-weather.ino](day-20-dht11-lcd-weather/day-20-dht11-lcd-weather.ino) | Day 20 | Arduino UNO (or compatible) | 3/5 |
| 45 | [Potentiometer-Controlled Servo](day-24-servo-potentiometer/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/03-actuators-sensors/day-24-servo-potentiometer/) | [day-24-servo-potentiometer/day-24-servo-potentiometer.ino](day-24-servo-potentiometer/day-24-servo-potentiometer.ino) | Day 24 | Arduino UNO (or compatible) | 2/5 |
| 46 | [PIR Motion Intruder Alarm](day-31-pir-intruder-alarm/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/03-actuators-sensors/day-31-pir-intruder-alarm/) | [day-31-pir-intruder-alarm/day-31-pir-intruder-alarm.ino](day-31-pir-intruder-alarm/day-31-pir-intruder-alarm.ino) | Day 31 | Arduino UNO (or compatible) | 2/5 |
| 47 | [3-State DC Motor Controller (Forward / Stop / Reverse)](day-32-dc-motor-3state/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/03-actuators-sensors/day-32-dc-motor-3state/) | [day-32-dc-motor-3state/day-32-dc-motor-3state.ino](day-32-dc-motor-3state/day-32-dc-motor-3state.ino) | Day 32 | Arduino UNO (or compatible) | 3/5 |
| 48 | [4-Button Stepper Quarter/Half Turn](day-33-stepper-four-buttons/README.md) | [interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/03-actuators-sensors/day-33-stepper-four-buttons/) | [day-33-stepper-four-buttons/day-33-stepper-four-buttons.ino](day-33-stepper-four-buttons/day-33-stepper-four-buttons.ino) | Day 33 | Arduino UNO (or compatible) | 3/5 |

## Common rules

- Never power motors, servos or LED strips from an Arduino I/O pin — use an external supply and tie all grounds together. See [WIRING_GUIDE.md](../../WIRING_GUIDE.md).
- Install libraries via **Tools → Manage Libraries…** (list in [LIBRARIES.md](../../LIBRARIES.md)); no third-party libraries are vendored.
- Never commit `secrets.h`; use `secrets.example.h` where present.
