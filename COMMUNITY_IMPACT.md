# Community Impact & Workshop Guide

## What this contributes

This repository is published as a **free, MIT-licensed open educational resource** for young people learning electronics and embedded programming. It comes from my own 44-day learning journey: I worked through these projects, then cleaned, audited and documented the whole path so someone else can follow it without hitting the same bugs or wading through duplicate folders. It is ready to be taught in community workshops (such as those run by **بشبابها** in Port Said) and to be reused by any school, club or self-learner without paying for a course.

The proficiency this path develops is spelled out project-by-project in [OUTCOMES.md](OUTCOMES.md). Concretely, the community contribution is:

| Contribution | What a learner or teacher gets |
|---|---|
| **71 deduplicated projects** | One clean path through 44 days of original lessons instead of two identical mirrors, a nested replica and 141 third-party example sketches |
| **Per-project wiring documentation** | 71 READMEs with exact pin maps, an SVG wiring diagram (`wiring.svg`), a machine-readable netlist (`wiring.json`) and step-by-step hookups derived from the code — not generic tutorials |
| **A documented difficulty ladder** | Six stages, five difficulty levels and a concept-first index showing where every programming idea is introduced and reinforced |
| **Published verification evidence** | [REPLICATION_AUDIT.md](REPLICATION_AUDIT.md) shows every hash comparison, replica decision and credential fix — learners can audit the curriculum itself |
| **Safety-by-default rules** | [WIRING_GUIDE.md](WIRING_GUIDE.md) covers common ground, external motor power, LED resistors, input pull-ups and 3.3 V/5 V level shifting |
| **Credential hygiene practice** | Four real credential leaks found and replaced with `secrets.example.h` + `.gitignore` — a practical security lesson baked into the WiFi projects |
| **Reproducible tooling** | `tools/` regenerates the entire repo from a source sketchbook and validates syntax, links and secrets in CI |

> Every capability listed in [OUTCOMES.md](OUTCOMES.md) maps to specific code and wiring in this repository — open the linked project to verify it.

## Six-session workshop plan (~17 contact hours + open lab)

| Session | Duration | Stage | Hands-on build | Concepts |
|---|---|---|---|---|
| 1 | 2 h | 01 Digital I/O | Traffic-light buttons → debounced toggle switch | `pinMode`, `INPUT_PULLUP`, edge detection, bounce |
| 2 | 3 h | 02 Analog, PWM & Serial | Potentiometer dimmer → serial RGB LED → light-to-pitch theremin | ADC, PWM, loops, `String`, functions |
| 3 | 3 h | 03 Actuators & Sensors | Servo + joystick → DC motor with H-bridge → DHT11 LCD weather station | `Servo`, `Stepper`, PWM motor speed, I2C/single-wire sensors |
| 4 | 3 h | 04 Displays & Protocols | IR remote decoder → sweeping radar + Processing plot → OLED/BMP085 | NEC IR, `pulseIn`, CSV serial protocol, OLED graphics |
| 5 | 3 h | 05 Matrix & Games | Bouncing ball → Pong → 5-level AI Ping Pong with OLED HUD | Frame buffers, state machines, `millis()` debounce, AI |
| 6 | 3 h | 06 IoT & Capstones | UDP-controlled RGB LED → touch rainbow → Asteroid Impact Simulator / ESP32-CAM | `WiFiS3`, UDP parsing, secrets hygiene, NeoPixel HSV |

Each session ends with a **show-and-tell** where learners explain one line of code and one wiring decision. The [ROADMAP.md](ROADMAP.md) concept ladder can be handed out as the course syllabus.

## Rough parts budget (estimates, not quotes)

Approximate 2026 retail ranges per learner or shared station:

| Kit | Estimated cost |
|---|---|
| Stage 1–2 starter (UNO-compatible board, breadboard, LEDs, buttons, resistors, 10 kΩ pots, buzzers, LDR) | ~$15–25 |
| Stage 3 add-on (SG90 servo, XY joystick, DC motor + L298N/TB6612FNG, 28BYJ-48 + ULN2003, 74HC595, DHT11, PIR, external 5 V supply) | ~$35–60 |
| Stage 4 add-on (16×2 LCD + contrast pot, IR receiver + remote, SSD1306 I2C OLED, HC-SR04, BMP085/BMP180) | ~$25–45 |
| Stage 5 board (Arduino UNO R4 WiFi; includes matrix, touch and WiFiS3) | ~$30–40 |
| Stage 6 extras (WS2812 strip, FTDI 3.3 V adapter, ESP32-CAM + 5 V 2 A supply) | ~$20–35 |

Shared stations cut per-learner cost substantially: one display, sensor or motor pack can serve pairs or triads. Software (Arduino IDE, Library Manager, Processing 4) is free.

## Safety checklist for facilitators

- [ ] External supply for every motor, servo and LED strip; **no load powered from an Arduino I/O pin**.
- [ ] All grounds tied together (Arduino GND ↔ external supply GND).
- [ ] 220 Ω (or appropriate) resistor in series with every LED; 330 Ω + 1000 µF capacitor on WS2812 data/power.
- [ ] Polarity checked before power-on (LED cathode, electrolytic stripe, buzzer +, servo brown wire).
- [ ] HC-SR04 Echo level-shifted when used with 3.3 V-only boards.
- [ ] ESD-aware handling, no soldering required for Stages 1–5.
- [ ] WiFi sketches use `secrets.example.h` → local `secrets.h`; never share or commit real credentials.
- [ ] ESP32-CAM flashed with its own 5 V ≥ 2 A supply and 3.3 V FTDI logic, not FTDI power.

## Accessibility and reuse

- English and Arabic terminology are both used in the community context; READMEs are plain-language and structured identically so they can be translated section by section.
- Every project lists exact parts and pins, so learners without a kit can still study the code, simulation logic and serial protocol.
- No paid platform, cloud account or third-party library binary is required: all libraries install through the free Arduino Library Manager.
- Licensed under [MIT](LICENSE) with upstream attributions in [NOTICE.md](NOTICE.md).
