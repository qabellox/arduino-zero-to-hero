# Arduino Zero to Hero — A Complete Physical-Computing Portfolio

**[Schematic index (live)](https://qabellox.github.io/arduino-zero-to-hero/schematics.html)** · **[Portfolio site (live)](https://qabellox.github.io/arduino-zero-to-hero/)** · **[Interactive example (Day 1)](https://qabellox.github.io/arduino-zero-to-hero/sketches/01-digital-io/day-1-traffic-buttons/)** · [CI status](https://github.com/qabellox/arduino-zero-to-hero/actions/workflows/qa.yml) · [MIT licence](LICENSE)

> No images are loaded from anywhere outside this repository: every badge that used
> to sit here was an external SVG that renders as a broken icon on networks that
> block `img.shields.io`. The two links above are the live pages.

An A-to-Z, project-driven Arduino curriculum rebuilt from **71 original student sketches** (Days 1–44, three hackathons, an ESP32-CAM streamer and two Processing radar visualizers). Every sketch is **deduplicated, bug-fixed, commented**, and ships with its own **README containing the exact pin map and step-by-step hardware hookup derived from the code**.

> Built by Adnan · Port Said, Egypt · [Live portfolio site](https://qabellox.github.io/arduino-zero-to-hero/)

## At a glance

| Metric | Value |
|---|---|
| Canonical polished sketches | **71** |
| Schematic sheets & netlists | **71 schematics drawn part by part** (board outline, header pads, each component as its own symbol with a reference designator) as `wiring.png` + `wiring.svg`, plus 71 `wiring.json` netlists. **Every project has its own interactive page** — press a button and the circuit closes, the LED it drives lights up, wires carry an animated current, parts can be dragged out of the way: `https://qabellox.github.io/arduino-zero-to-hero/sketches/<stage>/<project>/`. All 71 sheets on one page: [schematics.html](https://qabellox.github.io/arduino-zero-to-hero/schematics.html) |
| Automated checks | **71 projects × 10 rule families** in `tools/qa.py` + 72 unit tests, run in CI |
| Learning stages | **6** (difficulty 1 → 5) |
| Target boards | Arduino UNO, Arduino UNO R4 WiFi, AI-Thinker ESP32-CAM |
| Companion desktop visualizers | 2 Processing `.pde` radar plots |
| Source files audited | **2,717** in `D:\Esp32\Arduino` + **2,717** byte-identical mirror in `D:\flash memory\Arduino` |
| Redundant intra-tree copies removed | **205 files / 2,278,102 bytes** (135 duplicate clusters) |
| Third-party library examples excluded | **141** (from 23 installed library folders, ~49 MB — installed via Library Manager instead) |
| Secrets found and sanitized | **4** WiFi credential files (3 `secrets.h` + hardcoded ESP32-CAM SSID/password) |

## Why this repo is structured this way

The original folders contained a full **mirror copy** of the entire sketchbook, a **nested `Arduino/` replica** of 10 lessons, and **tens of megabytes of vendored third-party libraries and examples**. This repo keeps only the **71 distinct original works**, fixes real compile and wiring bugs found in them, and arranges them as a six-stage progression. The full evidence is in [REPLICATION_AUDIT.md](REPLICATION_AUDIT.md).

## Presentation, showcase & community

| Document | Purpose |
|---|---|
| [OUTCOMES.md](OUTCOMES.md) | Proficiency ladder by stage, mapped to the exact projects that demonstrate each skill |
| [PRESENTATION.md](PRESENTATION.md) | 10-minute university talk track, slide-by-slide script, live demo options and Q&A |
| [SHOWCASE.md](SHOWCASE.md) | Five capstone systems with architecture diagrams, exact line counts and skills demonstrated |
| [COMMUNITY_IMPACT.md](COMMUNITY_IMPACT.md) | Six-session workshop plan (~17 h), rough parts budget, facilitator safety checklist |
| [REVIEW.md](REVIEW.md) | Engineering review: what was wrong, what was fixed, what stays open, and how each claim is now verified |
| [QUICKSTART.md](QUICKSTART.md) | 15-minute path: install the IDE, pick a first sketch, upload, fix the usual problems |
| [CITATION.cff](CITATION.cff) | Academic citation metadata ("Cite this repository" on GitHub) |
| [CONTRIBUTING.md](CONTRIBUTING.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) | How to contribute and community standards |
| [SECURITY.md](SECURITY.md) | Credential hygiene, hardware safety, private vulnerability reporting |
| [tools/README.md](tools/README.md) | How the repository generates and verifies itself (pipeline + every check) |
| [LICENSE](LICENSE) · [NOTICE.md](NOTICE.md) | MIT licence for original work + upstream attributions |

## Curriculum map

| Stage | Focus | Projects | Difficulty | Est. time | Topics |
|---|---|---|---|---|---|
| [01-digital-io](sketches/01-digital-io/) | Digital I/O & Decisions | 7 | 1–2 | ~4 h | Buttons, LEDs, pull-up/pull-down resistors, edge detection, switch debounce |
| [02-analog-pwm-serial](sketches/02-analog-pwm-serial/) | Analog Input, PWM & Serial | 25 | 1–3 | ~10 h | ADC, voltage dividers, PWM dimming, for/while loops, String parsing, functions, arrays, passive/active buzzers, LDR |
| [03-actuators-sensors](sketches/03-actuators-sensors/) | Actuators, Motors & Sensors | 16 | 1–3 | ~10 h | Servos, joystick, DC motors + H-bridge, stepper + ULN2003, 74HC595 shift register, DHT11, PIR |
| [04-displays-comm](sketches/04-displays-comm/) | Displays & Serial Protocols | 9 | 2–5 | ~10 h | 4-bit HD44780 LCD, NEC IR remote, I2C SSD1306 OLED graphics, HC-SR04 ultrasonic, BMP085 pressure & barometric altimeter |
| [05-matrix-games](sketches/05-matrix-games/) | Embedded Graphics & Games | 5 | 2–5 | ~8 h | UNO R4 WiFi 8×12 LED matrix, packed bitmaps, frame buffers, Pong, 5-level AI opponent with OLED HUD |
| [06-iot-capstones](sketches/06-iot-capstones/) | IoT, Touch & Capstones | 9 | 3–5 | ~12 h | WiFiS3 UDP control, capacitive touch, HSV/NeoPixel fades, ESP32-CAM web stream, radar & asteroid simulators |

## Full project index

| # | Project | Original | Board | Difficulty | Concepts | Libraries |
|---|---|---|---|---|---|---|
| 01 | [Traffic Light with Three Push Buttons](sketches/01-digital-io/day-1-traffic-buttons/README.md) | Day 1 | Arduino UNO (or compatible) | 1/5 | pinMode, digitalWrite, digitalRead | core only |
| 02 | [Reading a Push Button over Serial](sketches/01-digital-io/day-10-pushbutton-read/README.md) | Day 10 | Arduino UNO (or compatible) | 1/5 | digitalRead, Serial.begin, Serial.println | core only |
| 03 | [Push Button as a Toggle Switch (Edge Detection)](sketches/01-digital-io/day-10-1-toggle-switch/README.md) | Day 10.1 | Arduino UNO (or compatible) | 2/5 | edge detection, state memory, debounce delay | core only |
| 04 | [Clean Debounced Toggle Switch](sketches/01-digital-io/day-24-1-debounced-toggle/README.md) | Day 24.1 | Arduino UNO (or compatible) | 2/5 | mechanical bounce, debounce, falling edge | core only |
| 05 | [Tilt Sensor LED Indicator](sketches/01-digital-io/day-13-tilt-switch/README.md) | Day 13 | Arduino UNO (or compatible) | 1/5 | digital input, INPUT_PULLUP, binary state | core only |
| 06 | [Button Without an External Resistor (INPUT_PULLUP)](sketches/01-digital-io/push-buttons-no-resistor/README.md) | Standalone experiment | Arduino UNO (or compatible) | 1/5 | floating input, internal pull-up, active-low wiring | core only |
| 07 | [Two-Button Dimmable LED with Buzzer Limits](sketches/01-digital-io/day-10-3-two-buttons-dimmable-led/README.md) | Day 10.3 | Arduino UNO (or compatible) | 2/5 | PWM analogWrite, external pull-up, clamping | core only |
| 08 | [Potentiometer Voltage Readout & Threshold Alarm](sketches/02-analog-pwm-serial/day-4-potentiometer-voltage-alarm/README.md) | Day 4 | Arduino UNO (or compatible) | 1/5 | analogRead, ADC 0–1023 → 0–5 V, if / else | core only |
| 09 | [PWM Dimmable LED with a Potentiometer](sketches/02-analog-pwm-serial/day-5-pwm-dimmable-led/README.md) | Day 5 | Arduino UNO (or compatible) | 1/5 | PWM, analogWrite, scaling 1023 → 255 | core only |
| 10 | [For-Loop LED Blink Patterns](sketches/02-analog-pwm-serial/day-6-led-blink-patterns/README.md) | Day 6 | Arduino UNO (or compatible) | 1/5 | for loop, nested timing, digitalWrite | core only |
| 11 | [For Loop Counter on Serial Monitor](sketches/02-analog-pwm-serial/day-6-1-for-loop-counter/README.md) | Day 6.1 | Arduino UNO (or compatible) | 1/5 | for loop, loop variable, Serial.println | core only |
| 12 | [While Loop Light Gate with Potentiometer](sketches/02-analog-pwm-serial/day-6-2-while-loop-threshold/README.md) | Day 6.2 | Arduino UNO (or compatible) | 2/5 | while loop, blocking loop, analog threshold | core only |
| 13 | [Blink LED N Times from Serial Input](sketches/02-analog-pwm-serial/day-7-serial-blink-count/README.md) | Day 7 | Arduino UNO (or compatible) | 1/5 | Serial.parseInt, blocking wait for input, for loop | core only |
| 14 | [Circle Area Calculator over Serial](sketches/02-analog-pwm-serial/day-7-2-circle-area/README.md) | Day 7.2 | Arduino UNO (or compatible) | 1/5 | Serial.parseFloat, float arithmetic, String messages | core only |
| 15 | [Read a Name from Serial Monitor](sketches/02-analog-pwm-serial/day-7-3-serial-name/README.md) | Day 7.3 | Arduino UNO (or compatible) | 1/5 | Serial.readString, String concatenation, interactive prompts | core only |
| 16 | [Pick an LED Colour by Serial Command](sketches/02-analog-pwm-serial/day-7-4-serial-led-colour/README.md) | Day 7.4 | Arduino UNO (or compatible) | 2/5 | String.trim, if / else if chain, case-insensitive comparison | core only |
| 17 | [Serial-Controlled RGB LED (12 Colours)](sketches/02-analog-pwm-serial/day-8-serial-rgb-led/README.md) | Day 8 | Arduino UNO (or compatible) | 2/5 | RGB colour mixing, PWM, equalsIgnoreCase | core only |
| 18 | [Dimmable LED Split into Functions](sketches/02-analog-pwm-serial/day-30-dimmable-led-functions/README.md) | Day 30 | Arduino UNO (or compatible) | 2/5 | function decomposition, parameters, return values | core only |
| 19 | [Grades Calculator (Arrays & Sorting)](sketches/02-analog-pwm-serial/day-29-grades-calculator/README.md) | Day 29 | Arduino UNO (or compatible) | 3/5 | float arrays, bubble sort, min / max / average | core only |
| 20 | [Serial-Triggered Active Buzzer](sketches/02-analog-pwm-serial/day-9-active-buzzer-input/README.md) | Day 9 | Arduino UNO (or compatible) | 1/5 | active vs passive buzzer, Serial.parseInt, threshold if | core only |
| 21 | [Passive Buzzer First Beep](sketches/02-analog-pwm-serial/day-9-3-passive-buzzer-basic/README.md) | Day 9.3 | Arduino UNO (or compatible) | 1/5 | passive buzzer, square wave, delayMicroseconds vs delay | core only |
| 22 | [Passive Buzzer Pulse Experiment](sketches/02-analog-pwm-serial/passive-buzzer-standalone/README.md) | Standalone experiment | Arduino UNO (or compatible) | 1/5 | passive buzzer, asymmetric duty cycle, delayMicroseconds | core only |
| 23 | [Potentiometer Threshold Alarm (Active Buzzer)](sketches/02-analog-pwm-serial/day-9-2-active-buzzer-pot/README.md) | Day 9.2 | Arduino UNO (or compatible) | 1/5 | analogRead, if / else, threshold = 1000 | core only |
| 24 | [Two-Speed Active Buzzer Pulses](sketches/02-analog-pwm-serial/day-9-3-active-buzzer-two-rates/README.md) | Day 9.3 | Arduino UNO (or compatible) | 2/5 | active buzzer, for loop, pulse rate | core only |
| 25 | [Manual Square-Wave Pitch with Potentiometer](sketches/02-analog-pwm-serial/day-9-4-passive-buzzer-manual-tone/README.md) | Day 9.4 | Arduino UNO (or compatible) | 2/5 | delayMicroseconds, frequency from half-period, passive buzzer | core only |
| 26 | [Potentiometer Pitch with tone()](sketches/02-analog-pwm-serial/day-9-5-passive-buzzer-tone-fn/README.md) | Day 9.5 | Arduino UNO (or compatible) | 2/5 | tone(), map(), passive buzzer | core only |
| 27 | [Reading a Photoresistor (LDR)](sketches/02-analog-pwm-serial/day-9-6-photoresistor-read/README.md) | Day 9.6 | Arduino UNO (or compatible) | 1/5 | voltage divider, LDR, analogRead | core only |
| 28 | [Light-Activated RGB Night Light](sketches/02-analog-pwm-serial/day-9-7-ldr-rgb-nightlight/README.md) | Day 9.7 | Arduino UNO (or compatible) | 2/5 | LDR threshold, RGB PWM, if / else if | core only |
| 29 | [Light-Controlled Buzzer Pulse](sketches/02-analog-pwm-serial/day-9-8-ldr-buzzer-pulse/README.md) | Day 9.8 | Arduino UNO (or compatible) | 2/5 | LDR, linear mapping, passive buzzer | core only |
| 30 | [Light-to-Pitch Theremin (Change Filter)](sketches/02-analog-pwm-serial/day-9-9-photo-buzzer-smoothed/README.md) | Day 9.9 | Arduino UNO (or compatible) | 3/5 | map(), tone(), delta threshold | core only |
| 31 | [Light-Controlled Bell (Timed Tone)](sketches/02-analog-pwm-serial/day-9-9-9-photo-bell/README.md) | Day 9.9.9 | Arduino UNO (or compatible) | 2/5 | tone(freq, duration), map(), LDR | core only |
| 32 | [Serial Frequency Genie (Function with Return)](sketches/02-analog-pwm-serial/day-31-1-passive-buzzer-serial-freq/README.md) | Day 31.1 | Arduino UNO (or compatible) | 2/5 | user-defined function, return value, Serial.parseInt | core only |
| 33 | [Serial-Controlled Servo Angle](sketches/03-actuators-sensors/day-11-servo-from-serial/README.md) | Day 11 | Arduino UNO (or compatible) | 2/5 | Servo library, attach/write, Serial.parseInt | Servo (built-in) |
| 34 | [Reading a 2-Axis Joystick](sketches/03-actuators-sensors/day-11-joystick-read/README.md) | Day 11 | Arduino UNO (or compatible) | 1/5 | analogRead (2 axes), digitalRead (button), INPUT_PULLUP | core only |
| 35 | [Light-Tracking Servo (Sun Tracker)](sketches/03-actuators-sensors/day-11-2-servo-photoresistor/README.md) | Day 11.2 | Arduino UNO (or compatible) | 2/5 | map analog → angle, Servo.write, LDR | Servo (built-in) |
| 36 | [2-Axis Joystick Pan-Tilt with Buzzer](sketches/03-actuators-sensors/day-11-4-joystick-two-servos/README.md) | Day 11.4 | Arduino UNO (or compatible) | 3/5 | two servos, 2-axis analog mapping, INPUT_PULLUP | Servo (built-in) |
| 37 | [Joystick 4-Direction LED + Button Tone](sketches/03-actuators-sensors/day-12-joystick-led-directions/README.md) | Day 12 | Arduino UNO (or compatible) | 3/5 | threshold/decade band, if / else if, tone() with duration | core only |
| 38 | [28BYJ-48 Stepper One Revolution per Press](sketches/03-actuators-sensors/day-14-stepper-28byj48/README.md) | Day 14 | Arduino UNO (or compatible) | 2/5 | Stepper library, steps per revolution, half-stepping | Stepper (built-in) |
| 39 | [DC Motor Forward at Full Speed](sketches/03-actuators-sensors/day-15-1-dc-motor-basic/README.md) | Day 15 | Arduino UNO (or compatible) | 1/5 | H-bridge direction pins, PWM speed pin, motor driver | core only |
| 40 | [Two-Button DC Motor Speed & Direction](sketches/03-actuators-sensors/day-15-2-dc-motor-two-buttons/README.md) | Day 15 | Arduino UNO (or compatible) | 3/5 | PWM speed ramp, direction control, INPUT_PULLUP | core only |
| 41 | [Joystick Speed & Direction DC Motor](sketches/03-actuators-sensors/day-16-1-dc-motor-joystick/README.md) | Day 16 | Arduino UNO (or compatible) | 3/5 | analog dead band, proportional PWM, joystick Y-axis | core only |
| 42 | [Tilt-Switch Safety Cutoff for DC Motor](sketches/03-actuators-sensors/day-16-2-dc-motor-tilt/README.md) | Day 16 (variant) | Arduino UNO (or compatible) | 2/5 | tilt switch, INPUT_PULLUP, fail-safe stop | core only |
| 43 | [74HC595 Shift Register 8-LED Chaser](sketches/03-actuators-sensors/day-17-shift-register-8-led/README.md) | Day 17 | Arduino UNO (or compatible) | 3/5 | serial-in parallel-out, shiftOut(), bit masks | core only |
| 44 | [DHT11 Temperature & Humidity on 16×2 LCD](sketches/03-actuators-sensors/day-20-dht11-lcd-weather/README.md) | Day 20 | Arduino UNO (or compatible) | 3/5 | DHT11 single-wire sensor, LiquidCrystal 4-bit mode, Celsius/Fahrenheit | DHT sensor library, LiquidCrystal (built-in) |
| 45 | [Potentiometer-Controlled Servo](sketches/03-actuators-sensors/day-24-servo-potentiometer/README.md) | Day 24 | Arduino UNO (or compatible) | 2/5 | Servo.write, analogRead, reverse linear mapping | Servo (built-in) |
| 46 | [PIR Motion Intruder Alarm](sketches/03-actuators-sensors/day-31-pir-intruder-alarm/README.md) | Day 31 | Arduino UNO (or compatible) | 2/5 | PIR sensor, digital input, function decomposition | core only |
| 47 | [3-State DC Motor Controller (Forward / Stop / Reverse)](sketches/03-actuators-sensors/day-32-dc-motor-3state/README.md) | Day 32 | Arduino UNO (or compatible) | 3/5 | state machine, modulo counter, rising/falling edge | core only |
| 48 | [4-Button Stepper Quarter/Half Turn](sketches/03-actuators-sensors/day-33-stepper-four-buttons/README.md) | Day 33 | Arduino UNO (or compatible) | 3/5 | Stepper.step, quarter/half revolution, 4-button control | Stepper (built-in) |
| 49 | [First 16×2 LCD Message](sketches/04-displays-comm/day-18-lcd-hello/README.md) | Day 18 | Arduino UNO (or compatible) | 2/5 | LiquidCrystal, 4-bit parallel LCD, lcd.begin | LiquidCrystal (built-in) |
| 50 | [Serial Calculator with LCD Output](sketches/04-displays-comm/day-19-lcd-calculator/README.md) | Day 19 | Arduino UNO (or compatible) | 3/5 | Serial.parseFloat, String operator, if / else if | LiquidCrystal (built-in) |
| 51 | [IR Remote Button Decoder](sketches/04-displays-comm/day-22-ir-remote-decoder/README.md) | Day 22 | Arduino UNO (or compatible) | 2/5 | IRremote.hpp, NEC command codes, IrReceiver.decode / resume | IRremote by Armin Joachimsmeyer |
| 52 | [IR Remote Motor Controller](sketches/04-displays-comm/day-23-ir-remote-motor/README.md) | Day 23 | Arduino UNO (or compatible) | 3/5 | IRremote.hpp, H-bridge motor control, pin conflict avoidance | IRremote by Armin Joachimsmeyer |
| 53 | [Sweeping Ultrasonic Radar + Processing Plot](sketches/04-displays-comm/day-23-radar-processing/README.md) | Day 23 | Arduino UNO (or compatible) | 4/5 | HC-SR04 pulseIn, Servo sweep, distance formula | Servo (built-in) |
| 54 | [SSD1306 OLED Graphics Toolkit](sketches/04-displays-comm/day-34-oled-graphics-primitives/README.md) | Day 34 | Arduino UNO (or compatible) | 3/5 | I2C / Wire, Adafruit_SSD1306, frame buffer | Adafruit GFX Library, Adafruit SSD1306 |
| 55 | [OLED Ultrasonic Rangefinder (cm & inches)](sketches/04-displays-comm/day-35-oled-ultrasonic-rangefinder/README.md) | Day 35 | Arduino UNO (or compatible) | 3/5 | HC-SR04, button edge toggle, state flag | Adafruit GFX Library, Adafruit SSD1306 |
| 56 | [BMP085 Pressure & Temperature on OLED](sketches/04-displays-comm/day-36-bmp085-oled-weather/README.md) | Day 36 | Arduino UNO (or compatible) | 3/5 | BMP085 I2C sensor, Adafruit_BMP085, Pascals | Adafruit GFX Library, Adafruit SSD1306, Adafruit BMP085 Library |
| 57 | [Barometric Altimeter with Exponential Smoothing](sketches/04-displays-comm/day-37-barometric-altimeter/README.md) | Day 37 | Arduino UNO (or compatible) | 5/5 | barometric formula, reference pressure, exponential moving average | Adafruit GFX Library, Adafruit SSD1306, Adafruit BMP085 Library |
| 58 | [LED Matrix Scrolling Name Banner](sketches/05-matrix-games/day-25-led-matrix-scrolling-text/README.md) | Day 25 | Arduino UNO R4 WiFi | 2/5 | Arduino_LED_Matrix, ArduinoGraphics, Font_5x7 | Arduino_LED_Matrix (built-in on R4), ArduinoGraphics (built-in on R4) |
| 59 | [LED Matrix Custom Bitmaps (Smiley & Heart)](sketches/05-matrix-games/day-26-led-matrix-bitmaps/README.md) | Day 26 | Arduino UNO R4 WiFi | 2/5 | bit-packed frame, uint32_t bitmap, loadFrame | Arduino_LED_Matrix (built-in on R4) |
| 60 | [Bouncing Ball Frame-Buffer Animation](sketches/05-matrix-games/day-27-bouncing-ball/README.md) | Day 27 | Arduino UNO R4 WiFi | 3/5 | 2D frame buffer, byte frame[8][12], renderBitmap | ArduinoGraphics (built-in on R4), Arduino_LED_Matrix (built-in on R4) |
| 61 | [Pong on the LED Matrix (2 Buttons + Buzzer)](sketches/05-matrix-games/day-28-pong-game/README.md) | Day 28 | Arduino UNO R4 WiFi | 4/5 | game loop, paddle collision, score & lives | ArduinoGraphics (built-in on R4), Arduino_LED_Matrix (built-in on R4) |
| 62 | [AI Ping Pong — 5-Level Game with OLED HUD](sketches/05-matrix-games/day-28-1-ai-ping-pong-oled/README.md) | Day 28.1 | Arduino UNO R4 WiFi | 5/5 | AI opponent, state machine, millis() debouncing | ArduinoGraphics (built-in on R4), Arduino_LED_Matrix (built-in on R4), Adafruit GFX Library, Adafruit SSD1306 |
| 63 | [WiFi UDP Single-Intensity RGB LED](sketches/06-iot-capstones/day-38-wifi-udp-led/README.md) | Day 38 | Arduino UNO R4 WiFi | 4/5 | WiFiS3, WiFiUDP, UDP server | WiFiS3 (built-in on R4 WiFi) |
| 64 | [WiFi UDP Full RGB LED (r,g,b)](sketches/06-iot-capstones/day-39-wifi-udp-rgb/README.md) | Day 39 | Arduino UNO R4 WiFi | 4/5 | WiFiS3, WiFiUDP, CSV packet parsing | WiFiS3 (built-in on R4 WiFi) |
| 65 | [WiFi UDP RGB LED — Cleaned-Up Revision](sketches/06-iot-capstones/day-40-wifi-udp-rgb-clean/README.md) | Day 40 | Arduino UNO R4 WiFi | 4/5 | WiFiS3, WiFiUDP, String parsing | WiFiS3 (built-in on R4 WiFi) |
| 66 | [Capacitive-Touch Rainbow on Built-in NeoPixel](sketches/06-iot-capstones/day-42-r4-touch-rainbow-neopixel/README.md) | Day 42 | Arduino UNO R4 WiFi | 3/5 | touchRead(), Adafruit_NeoPixel, ColorHSV / gamma32 | Adafruit NeoPixel |
| 67 | [Touch-Activated RGB Hue Cycle (No Library)](sketches/06-iot-capstones/day-43-r4-touch-rgb-hue/README.md) | Day 43 | Arduino UNO R4 WiFi | 3/5 | manual RGB colour wheel, PWM, touchRead | core only |
| 68 | [Touch Rainbow with Smooth Fade-Out](sketches/06-iot-capstones/day-44-r4-touch-fade-rainbow/README.md) | Day 44 | Arduino UNO R4 WiFi | 4/5 | fade in / fade out, millis() state timer, brightness slew rate | Adafruit NeoPixel |
| 69 | [ESP32-CAM WiFi Camera Web Server](sketches/06-iot-capstones/esp32-cam-web-server/README.md) | ESP32-CAM module | AI-Thinker ESP32-CAM | 5/5 | esp_camera, PSRAM detection, OV2640/OV3660 tuning | esp_camera, esp_http_server (ESP32 Arduino core — ESP32 boards package ≥ 2.0) |
| 70 | [Hackathon 2 — Planetary Defense Radar](sketches/06-iot-capstones/hackathon-2-planetary-defense-radar/README.md) | Hackathon 2 | Arduino UNO (or compatible) | 5/5 | sensor fusion, HC-SR04, Servo sweep | Servo (built-in), Stepper (built-in) |
| 71 | [Hackathon — Asteroid Impact Simulator](sketches/06-iot-capstones/hackathon-asteroid-impact-sim/README.md) | Hackathon | Arduino UNO (or compatible) | 5/5 | multi-sensor UI, smoothRead averaging, map / pow intensity curve | Adafruit GFX Library, Adafruit SSD1306, Adafruit NeoPixel |

## Start here

0. In a hurry? [QUICKSTART.md](QUICKSTART.md) gets the first sketch running in 15 minutes.
1. Read [OUTCOMES.md](OUTCOMES.md) for what this path teaches, then [ROADMAP.md](ROADMAP.md) for the recommended order, difficulty curve and concept ladder.
2. Read [HARDWARE.md](HARDWARE.md) and [WIRING_GUIDE.md](WIRING_GUIDE.md) before your first circuit.
3. Read [LIBRARIES.md](LIBRARIES.md) and install the libraries you need (none are vendored here).
4. Open any sketch folder's `README.md` — each one lists the board, parts, exact pin map, step-by-step wiring, Serial Monitor usage, and what was fixed from the original.
5. Build in order: **Stage 1** needs only LEDs and buttons; **Stage 6** ends with a live ESP32-CAM stream and two full hackathon systems.

## Safety & credentials

- **Never power a motor, servo or WS2812 strip from an Arduino I/O pin.** Use an external supply sized for the load and tie all grounds together.
- **Never commit real WiFi credentials.** `secrets.h` is git-ignored; copy `secrets.example.h` → `secrets.h` in each WiFi sketch and enter your own values.

## Verification

Everything in this repository is generated from a small set of sources and then
checked automatically, so the documentation cannot silently drift from the code.

```bash
python -m pytest tests -q      # 52 unit + integration tests (generators, schematic geometry, QA rules)
python tools/qa.py --strict    # 9 rule families over all 71 projects
```

What the suite proves on every push ([`qa.yml`](.github/workflows/qa.yml)):

| Rule family | What it guarantees |
|---|---|
| structure | manifest schema, `folder == slug == sketch.ino`, all four files per project, every file a README promises exists |
| syntax | balanced delimiters (comments/strings respected), `setup()`/`loop()` present, LF endings |
| metadata | the generated `.ino` header, README title, difficulty badge and stage index agree with `manifest.json` |
| netlist | `wiring.json` ⇄ README pin table ⇄ pins actually used in the sketch (resolved through `#define`s and library constructors) |
| hardware | no `analogWrite()` on a pin without PWM, no unbounded `pulseIn()`, no unchecked `udp.read()` |
| secrets | no credentials, no committed `secrets.h`, `secrets.example.h` required next to every WiFi sketch |
| links | every relative Markdown and image link resolves |
| freshness | README, ROADMAP, audit docs, stage indexes, site, all 71 schematics and all 71 interactive pages equal their generators' output |
| hygiene | no vendored libraries, no build artefacts |

Add `arduino-cli` compile verification with [`compile.yml`](.github/workflows/compile.yml)
(scheduled and manual): it installs the AVR, Renesas and ESP32 cores plus the
libraries from [LIBRARIES.md](LIBRARIES.md) and compiles every sketch for the board
named in `manifest.json`.

The pipeline itself is documented in [tools/README.md](tools/README.md).

## Attribution

Original sketches and learning progression: Adnan. Third-party libraries are referenced by name (never vendored) and retain their own licences. The `ESP32_CAM/` support files (`app_httpd.cpp`, `camera_index.h`, `camera_pins.h`, `board_config.h`, `partitions.csv`) come from the Espressif camera WebServer example and retain their original upstream licences; see [NOTICE.md](NOTICE.md).
