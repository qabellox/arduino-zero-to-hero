# Learning Outcomes & Demonstrated Proficiency

This curriculum is itself the evidence of progression. It was built from a real 44-day self-directed learning journey: the original sketches show a beginner moving from a first LED to servos, motors, displays, I2C sensors, LED-matrix games, UDP lighting and a live ESP32-CAM stream. I then deduplicated the work, fixed the real bugs, wrote wiring documentation for every project and published the whole path so anyone can follow the same steps.

The outcomes below are **competencies demonstrated by the code and wiring in this repository** — what a learner can do after completing each stage. They are not survey results or classroom statistics; they are directly verifiable by opening the projects listed beside each claim.

## Proficiency ladder by stage

| Stage | Proficiency reached | Verified by |
|---|---|---|
| **01 Digital I/O** | Wire LEDs with current-limiting resistors; choose `INPUT_PULLUP` vs external pull-up/pull-down; detect press/release edges and reject switch bounce with a debounce state | `day-1-traffic-buttons`, `day-10-pushbutton-read`, `day-10-1-toggle-switch`, `day-24-1-debounced-toggle`, `day-13-tilt-switch` |
| **02 Analog, PWM, Serial & Sound** | Read ADC values and scale 0–1023 → 0–5 V or 0–255 PWM; use `for`/`while`, `Serial.parseInt/parseFloat/readString`, `String.trim()`, functions with return values, float arrays and bubble sort; distinguish active vs passive buzzers and synthesize pitch with `tone()` or manual square waves | `day-4-potentiometer-voltage-alarm`, `day-5-pwm-dimmable-led`, `day-29-grades-calculator`, `day-30-dimmable-led-functions`, `day-9-9-photo-buzzer-smoothed`, `day-31-1-passive-buzzer-serial-freq` |
| **03 Actuators & Sensors** | Drive hobby servos from potentiometers, LDRs and joysticks; control DC motor speed and direction through an H-bridge with an external supply; run a 28BYJ-48 stepper through ULN2003; expand outputs with a 74HC595 shift register; read DHT11 and PIR sensors; design fail-safe motor cutoffs | `day-11-4-joystick-two-servos`, `day-15-2-dc-motor-two-buttons`, `day-16-2-dc-motor-tilt`, `day-17-shift-register-8-led`, `day-20-dht11-lcd-weather`, `day-32-dc-motor-3state` |
| **04 Displays & Serial Protocols** | Wire a 4-bit HD44780 LCD with contrast control; decode NEC IR remote frames; drive an SSD1306 OLED over I2C with GFX primitives; measure distance with HC-SR04 `pulseIn`; share an I2C bus between OLED and BMP085; compute altitude from the barometric formula and smooth noisy readings | `day-19-lcd-calculator`, `day-22-ir-remote-decoder`, `day-23-radar-processing`, `day-34-oled-graphics-primitives`, `day-37-barometric-altimeter` |
| **05 Embedded Graphics & Games** | Build 8×12 bitmaps and 2D frame buffers on UNO R4 WiFi; implement collision detection, paddle control, scoring and lives; structure a 615-line finite state machine with countdowns, AI difficulty levels, `millis()` debouncing, power-up effects and graceful fallback when an optional OLED is absent | `day-26-led-matrix-bitmaps`, `day-27-bouncing-ball`, `day-28-pong-game`, `day-28-1-ai-ping-pong-oled` |
| **06 IoT, Touch & Capstones** | Join WiFi and host a UDP server on port 12345; parse and validate `r,g,b` packets; use capacitive touch (`touchRead`) and HSV/gamma-corrected NeoPixel colour; configure an ESP32-CAM with PSRAM-aware frame buffers and stream MJPEG over HTTP; combine multiple sensors, actuators and an OLED into a single working system; keep credentials out of version control | `day-38-wifi-udp-led`, `day-40-wifi-udp-rgb-clean`, `day-44-r4-touch-fade-rainbow`, `esp32-cam-web-server`, `hackathon-2-planetary-defense-radar`, `hackathon-asteroid-impact-sim` |

## End-of-curriculum proficiency checklist

After completing the 71 projects, a learner can:

- [ ] Read a circuit hookup from a pin map and wire it safely with correct polarity, resistors and a shared ground.
- [ ] Select the right board for a task (UNO vs UNO R4 WiFi vs ESP32-CAM) and explain what pins and libraries differ.
- [ ] Power motors, servos and LED strips from an external supply without overloading an I/O pin.
- [ ] Write readable C/C++ Arduino code with `setup()`, `loop()`, typed constants, helper functions and state variables.
- [ ] Choose between blocking `delay()` and `millis()`-based timing, and explain why a state machine scales better.
- [ ] Debug a circuit using Serial Monitor output, threshold calibration and known-good I2C addresses.
- [ ] Integrate digital, analogue, PWM, I2C, single-wire, ultrasonic and IR sensors in one system.
- [ ] Build a desktop visualization from a microcontroller's serial stream (`angle,distance.` → Processing radar).
- [ ] Apply smoothing/filtering (`smoothRead`, exponential moving average) and physical formulas to raw sensor data.
- [ ] Structure a multi-screen interactive application with menus, countdowns, scores and graceful hardware fallback.
- [ ] Host a UDP service, parse text protocols defensively (bounds checking, `constrain()`) and send a reply.
- [ ] Handle WiFi credentials with `secrets.example.h` + `.gitignore` rather than hardcoding them.
- [ ] Diagnose duplicate/redundant files with SHA-256 hashing and audit a repository before publishing it.
- [ ] Document a project so a stranger can rebuild it from the code alone: pin map, wiring steps, libraries, board and serial baud.

## How this is a community contribution

Publishing the cleaned path turns a personal learning record into a reusable teaching asset: 71 projects, 71 wiring diagrams (`wiring.svg`), 71 netlists (`wiring.json`), 71 READMEs, a concept ladder, a six-session workshop plan, a parts budget and a safety checklist. Anyone — a student, a youth initiative such as **بشبابها**, or a classroom — can start at Stage 1 and reach the capstones without reinventing the mistakes that were already found and fixed here.
