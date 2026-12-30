# A-to-Z Arduino Learning Roadmap

This roadmap turns the 71 original sketches into a six-stage course. The original `Day_`
numbers record the order the lessons were built in, not the order they are easiest to learn
in: days 30 to 33 deliberately revisit earlier topics with functions and state machines. Build
in stage order; the day numbers are there for provenance.

## Difficulty curve

| Stage | Focus | Sketches | Difficulty | Est. time | Milestone build |
|---|---|---|---|---|---|
| 1 | Digital I/O & Decisions | 7 | ★☆☆☆☆ – ★★☆☆☆ | ~4 h | Debounced toggle switch (`day-24-1-debounced-toggle`) |
| 2 | Analog, PWM, Serial & Sound | 25 | ★☆☆☆☆ – ★★★☆☆ | ~10 h | Light-to-pitch theremin (`day-9-9-photo-buzzer-smoothed`) & grades sorter (`day-29-grades-calculator`) |
| 3 | Actuators, Motors & Sensors | 16 | ★☆☆☆☆ – ★★★☆☆ | ~10 h | DHT11 weather LCD (`day-20-dht11-lcd-weather`) & 3-state motor (`day-32-dc-motor-3state`) |
| 4 | Displays & Serial Protocols | 9 | ★★☆☆☆ – ★★★★★ | ~10 h | Sweeping radar + Processing plot (`day-23-radar-processing`), barometric altimeter (`day-37-barometric-altimeter`) |
| 5 | Embedded Graphics & Games | 5 | ★★☆☆☆ – ★★★★★ | ~8 h | 5-level AI Ping Pong with OLED HUD (`day-28-1-ai-ping-pong-oled`) |
| 6 | IoT, Touch & Capstones | 9 | ★★★☆☆ – ★★★★★ | ~12 h | ESP32-CAM web stream (`esp32-cam-web-server`) & Asteroid Impact Simulator (`hackathon-asteroid-impact-sim`) |

**Total: ~54 hours** of hands-on work if you build every sketch, or ~18 hours for a condensed highlights path (one project per concept).

## The concept ladder (what is introduced when)

| Concept | First appears | Reinforced / mastered in |
|---|---|---|
| `pinMode` / `digitalWrite` / `digitalRead` | Stage 01 · `day-1-traffic-buttons` | Stage 01 toggle & tilt sketches |
| `INPUT_PULLUP` vs external pull-up/down | Stage 01 · `day-1-traffic-buttons`, `day-10-pushbutton-read` | Stage 01 toggle, Stage 03 joystick/buttons |
| Edge detection & debounce | Stage 01 · `day-10-1-toggle-switch`, `day-24-1-debounced-toggle` | Stage 04 rangefinder, Stage 05 AI Pong (`millis()`) |
| `analogRead` + ADC scaling | Stage 02 · `day-4-potentiometer-voltage-alarm` | Stage 02 dimmer, Stage 03 servos/joystick, Stage 06 pots |
| `analogWrite` (PWM) | Stage 02 · `day-5-pwm-dimmable-led` | Stage 02 RGB, Stage 03 DC motors, Stage 06 hue cycle |
| `for` / `while` loops | Stage 02 · `day-6-led-blink-patterns` … `day-6-2-while-loop-threshold` | Stage 02 blink count, Stage 04 radar sweeps |
| Serial input (`parseInt`, `parseFloat`, `readString`) | Stage 02 · `day-7-serial-blink-count` … `day-7-4-serial-led-colour` | Stage 02 calculator, Stage 03 serial servo |
| User-defined functions & return values | Stage 02 · `day-30-dimmable-led-functions`, `day-31-1-passive-buzzer-serial-freq` | Stage 04 `calculateDistance`, Stage 05 game helpers |
| Arrays & sorting | Stage 02 · `day-29-grades-calculator` | Stage 05 `frame[8][12]` game buffers |
| Active vs passive buzzer, `tone()` | Stage 02 · `day-9-active-buzzer-input` → `day-9-5-passive-buzzer-tone-fn` | Stage 03 PIR alarm, Stage 05 Pong, Stage 06 impact sim |
| Servo control (`Servo.h`) | Stage 03 · `day-11-servo-from-serial` | Stage 03 pan/tilt, Stage 04 radar, Hackathon 2 |
| H-bridge DC motor direction + speed | Stage 03 · `day-15-1-dc-motor-basic` | Stage 03 joystick/tilt/3-state, Stage 04 IR motor |
| Stepper motor (`Stepper.h`) | Stage 03 · `day-14-stepper-28byj48` | Stage 03 4-button, Hackathon 2 turret |
| Shift register (`shiftOut`) | Stage 03 · `day-17-shift-register-8-led` | Pin-expansion foundation |
| Digital sensors (DHT11, PIR) & I2C (BMP085) | Stage 03 · `day-20-dht11-lcd-weather`, Stage 04 · `day-36-bmp085-oled-weather` | Stage 04 altimeter |
| 4-bit parallel LCD (`LiquidCrystal`) | Stage 04 · `day-18-lcd-hello` | Stage 04 calculator, DHT11 weather |
| IR remote decoding (`IRremote.hpp`) | Stage 04 · `day-22-ir-remote-decoder` | Stage 04 IR motor controller |
| Ultrasonic `pulseIn` & CSV serial protocol | Stage 04 · `day-23-radar-processing` | Stage 04 rangefinder, Hackathon 2 + Processing |
| I2C OLED / GFX primitives (`Adafruit_SSD1306`) | Stage 04 · `day-34-oled-graphics-primitives` | Stage 04/05/06 dashboards |
| State machine, graceful fallback, `millis()` timing | Stage 05 · `day-28-1-ai-ping-pong-oled` | Stage 06 touch fade & IoT parsers |
| WiFi / UDP (`WiFiS3`) & secrets hygiene | Stage 06 · `day-38-wifi-udp-led` | Stage 06 Day 39/40 RGB parsers |
| Capacitive touch + HSV / NeoPixel | Stage 06 · `day-42-r4-touch-rainbow-neopixel` | Stage 06 Day 43/44, Asteroid sim |
| ESP32-CAM streaming & PSRAM | Stage 06 · `esp32-cam-web-server` | Capstone |

## Stage-by-stage project list

### Digital I/O & Decisions (`sketches/01-digital-io/`)

7 sketches · difficulty 1–2 · about ~4 h · Buttons, LEDs, pull-up/pull-down resistors, edge detection, switch debounce.

- **01. [Traffic Light with Three Push Buttons](sketches/01-digital-io/day-1-traffic-buttons/README.md)** · `Day 1` · Arduino UNO (or compatible) · 1/5 · pinMode, digitalWrite, digitalRead, INPUT_PULLUP
- **02. [Reading a Push Button over Serial](sketches/01-digital-io/day-10-pushbutton-read/README.md)** · `Day 10` · Arduino UNO (or compatible) · 1/5 · digitalRead, Serial.begin, Serial.println, INPUT vs pull-down resistor
- **03. [Push Button as a Toggle Switch (Edge Detection)](sketches/01-digital-io/day-10-1-toggle-switch/README.md)** · `Day 10.1` · Arduino UNO (or compatible) · 2/5 · edge detection, state memory, debounce delay, INPUT_PULLUP
- **04. [Clean Debounced Toggle Switch](sketches/01-digital-io/day-24-1-debounced-toggle/README.md)** · `Day 24.1` · Arduino UNO (or compatible) · 2/5 · mechanical bounce, debounce, falling edge, state machine
- **05. [Tilt Sensor LED Indicator](sketches/01-digital-io/day-13-tilt-switch/README.md)** · `Day 13` · Arduino UNO (or compatible) · 1/5 · digital input, INPUT_PULLUP, binary state, conditional output
- **06. [Button Without an External Resistor (INPUT_PULLUP)](sketches/01-digital-io/push-buttons-no-resistor/README.md)** · `Standalone experiment` · Arduino UNO (or compatible) · 1/5 · floating input, internal pull-up, active-low wiring
- **07. [Two-Button Dimmable LED with Buzzer Limits](sketches/01-digital-io/day-10-3-two-buttons-dimmable-led/README.md)** · `Day 10.3` · Arduino UNO (or compatible) · 2/5 · PWM analogWrite, external pull-up, clamping, buzzer feedback

### Analog Input, PWM & Serial (`sketches/02-analog-pwm-serial/`)

25 sketches · difficulty 1–3 · about ~10 h · ADC, voltage dividers, PWM dimming, for/while loops, String parsing, functions, arrays, passive/active buzzers, LDR.

- **08. [Potentiometer Voltage Readout & Threshold Alarm](sketches/02-analog-pwm-serial/day-4-potentiometer-voltage-alarm/README.md)** · `Day 4` · Arduino UNO (or compatible) · 1/5 · analogRead, ADC 0–1023 → 0–5 V, if / else, Serial.print
- **09. [PWM Dimmable LED with a Potentiometer](sketches/02-analog-pwm-serial/day-5-pwm-dimmable-led/README.md)** · `Day 5` · Arduino UNO (or compatible) · 1/5 · PWM, analogWrite, scaling 1023 → 255, analogRead
- **10. [For-Loop LED Blink Patterns](sketches/02-analog-pwm-serial/day-6-led-blink-patterns/README.md)** · `Day 6` · Arduino UNO (or compatible) · 1/5 · for loop, nested timing, digitalWrite, delay
- **11. [For Loop Counter on Serial Monitor](sketches/02-analog-pwm-serial/day-6-1-for-loop-counter/README.md)** · `Day 6.1` · Arduino UNO (or compatible) · 1/5 · for loop, loop variable, Serial.println
- **12. [While Loop Light Gate with Potentiometer](sketches/02-analog-pwm-serial/day-6-2-while-loop-threshold/README.md)** · `Day 6.2` · Arduino UNO (or compatible) · 2/5 · while loop, blocking loop, analog threshold, real-time sampling
- **13. [Blink LED N Times from Serial Input](sketches/02-analog-pwm-serial/day-7-serial-blink-count/README.md)** · `Day 7` · Arduino UNO (or compatible) · 1/5 · Serial.parseInt, blocking wait for input, for loop
- **14. [Circle Area Calculator over Serial](sketches/02-analog-pwm-serial/day-7-2-circle-area/README.md)** · `Day 7.2` · Arduino UNO (or compatible) · 1/5 · Serial.parseFloat, float arithmetic, String messages
- **15. [Read a Name from Serial Monitor](sketches/02-analog-pwm-serial/day-7-3-serial-name/README.md)** · `Day 7.3` · Arduino UNO (or compatible) · 1/5 · Serial.readString, String concatenation, interactive prompts
- **16. [Pick an LED Colour by Serial Command](sketches/02-analog-pwm-serial/day-7-4-serial-led-colour/README.md)** · `Day 7.4` · Arduino UNO (or compatible) · 2/5 · String.trim, if / else if chain, case-insensitive comparison, digitalWrite
- **17. [Serial-Controlled RGB LED (12 Colours)](sketches/02-analog-pwm-serial/day-8-serial-rgb-led/README.md)** · `Day 8` · Arduino UNO (or compatible) · 2/5 · RGB colour mixing, PWM, equalsIgnoreCase, String commands
- **18. [Dimmable LED Split into Functions](sketches/02-analog-pwm-serial/day-30-dimmable-led-functions/README.md)** · `Day 30` · Arduino UNO (or compatible) · 2/5 · function decomposition, parameters, return values, map()
- **19. [Grades Calculator (Arrays & Sorting)](sketches/02-analog-pwm-serial/day-29-grades-calculator/README.md)** · `Day 29` · Arduino UNO (or compatible) · 3/5 · float arrays, bubble sort, min / max / average, Serial.parseFloat
- **20. [Serial-Triggered Active Buzzer](sketches/02-analog-pwm-serial/day-9-active-buzzer-input/README.md)** · `Day 9` · Arduino UNO (or compatible) · 1/5 · active vs passive buzzer, Serial.parseInt, threshold if
- **21. [Passive Buzzer First Beep](sketches/02-analog-pwm-serial/day-9-3-passive-buzzer-basic/README.md)** · `Day 9.3` · Arduino UNO (or compatible) · 1/5 · passive buzzer, square wave, delayMicroseconds vs delay
- **22. [Passive Buzzer Pulse Experiment](sketches/02-analog-pwm-serial/passive-buzzer-standalone/README.md)** · `Standalone experiment` · Arduino UNO (or compatible) · 1/5 · passive buzzer, asymmetric duty cycle, delayMicroseconds
- **23. [Potentiometer Threshold Alarm (Active Buzzer)](sketches/02-analog-pwm-serial/day-9-2-active-buzzer-pot/README.md)** · `Day 9.2` · Arduino UNO (or compatible) · 1/5 · analogRead, if / else, threshold = 1000, active buzzer
- **24. [Two-Speed Active Buzzer Pulses](sketches/02-analog-pwm-serial/day-9-3-active-buzzer-two-rates/README.md)** · `Day 9.3` · Arduino UNO (or compatible) · 2/5 · active buzzer, for loop, pulse rate, delay
- **25. [Manual Square-Wave Pitch with Potentiometer](sketches/02-analog-pwm-serial/day-9-4-passive-buzzer-manual-tone/README.md)** · `Day 9.4` · Arduino UNO (or compatible) · 2/5 · delayMicroseconds, frequency from half-period, passive buzzer, analog scaling
- **26. [Potentiometer Pitch with tone()](sketches/02-analog-pwm-serial/day-9-5-passive-buzzer-tone-fn/README.md)** · `Day 9.5` · Arduino UNO (or compatible) · 2/5 · tone(), map(), passive buzzer, frequency 50–4000 Hz
- **27. [Reading a Photoresistor (LDR)](sketches/02-analog-pwm-serial/day-9-6-photoresistor-read/README.md)** · `Day 9.6` · Arduino UNO (or compatible) · 1/5 · voltage divider, LDR, analogRead, serial logging
- **28. [Light-Activated RGB Night Light](sketches/02-analog-pwm-serial/day-9-7-ldr-rgb-nightlight/README.md)** · `Day 9.7` · Arduino UNO (or compatible) · 2/5 · LDR threshold, RGB PWM, if / else if
- **29. [Light-Controlled Buzzer Pulse](sketches/02-analog-pwm-serial/day-9-8-ldr-buzzer-pulse/README.md)** · `Day 9.8` · Arduino UNO (or compatible) · 2/5 · LDR, linear mapping, passive buzzer, unsigned delay safety
- **30. [Light-to-Pitch Theremin (Change Filter)](sketches/02-analog-pwm-serial/day-9-9-photo-buzzer-smoothed/README.md)** · `Day 9.9` · Arduino UNO (or compatible) · 3/5 · map(), tone(), delta threshold, noise filtering
- **31. [Light-Controlled Bell (Timed Tone)](sketches/02-analog-pwm-serial/day-9-9-9-photo-bell/README.md)** · `Day 9.9.9` · Arduino UNO (or compatible) · 2/5 · tone(freq, duration), map(), LDR, non-latching sound
- **32. [Serial Frequency Genie (Function with Return)](sketches/02-analog-pwm-serial/day-31-1-passive-buzzer-serial-freq/README.md)** · `Day 31.1` · Arduino UNO (or compatible) · 2/5 · user-defined function, return value, Serial.parseInt, tone() / noTone()

### Actuators, Motors & Sensors (`sketches/03-actuators-sensors/`)

16 sketches · difficulty 1–3 · about ~10 h · Servos, joystick, DC motors + H-bridge, stepper + ULN2003, 74HC595 shift register, DHT11, PIR.

- **33. [Serial-Controlled Servo Angle](sketches/03-actuators-sensors/day-11-servo-from-serial/README.md)** · `Day 11` · Arduino UNO (or compatible) · 2/5 · Servo library, attach/write, Serial.parseInt, blocking input wait
- **34. [Reading a 2-Axis Joystick](sketches/03-actuators-sensors/day-11-joystick-read/README.md)** · `Day 11` · Arduino UNO (or compatible) · 1/5 · analogRead (2 axes), digitalRead (button), INPUT_PULLUP, serial logging
- **35. [Light-Tracking Servo (Sun Tracker)](sketches/03-actuators-sensors/day-11-2-servo-photoresistor/README.md)** · `Day 11.2` · Arduino UNO (or compatible) · 2/5 · map analog → angle, Servo.write, LDR, proportional control
- **36. [2-Axis Joystick Pan-Tilt with Buzzer](sketches/03-actuators-sensors/day-11-4-joystick-two-servos/README.md)** · `Day 11.4` · Arduino UNO (or compatible) · 3/5 · two servos, 2-axis analog mapping, INPUT_PULLUP, digital buzzer
- **37. [Joystick 4-Direction LED + Button Tone](sketches/03-actuators-sensors/day-12-joystick-led-directions/README.md)** · `Day 12` · Arduino UNO (or compatible) · 3/5 · threshold/decade band, if / else if, tone() with duration, noTone()
- **38. [28BYJ-48 Stepper One Revolution per Press](sketches/03-actuators-sensors/day-14-stepper-28byj48/README.md)** · `Day 14` · Arduino UNO (or compatible) · 2/5 · Stepper library, steps per revolution, half-stepping, INPUT_PULLUP
- **39. [DC Motor Forward at Full Speed](sketches/03-actuators-sensors/day-15-1-dc-motor-basic/README.md)** · `Day 15` · Arduino UNO (or compatible) · 1/5 · H-bridge direction pins, PWM speed pin, motor driver
- **40. [Two-Button DC Motor Speed & Direction](sketches/03-actuators-sensors/day-15-2-dc-motor-two-buttons/README.md)** · `Day 15` · Arduino UNO (or compatible) · 3/5 · PWM speed ramp, direction control, INPUT_PULLUP, state clamping
- **41. [Joystick Speed & Direction DC Motor](sketches/03-actuators-sensors/day-16-1-dc-motor-joystick/README.md)** · `Day 16` · Arduino UNO (or compatible) · 3/5 · analog dead band, proportional PWM, joystick Y-axis, H-bridge
- **42. [Tilt-Switch Safety Cutoff for DC Motor](sketches/03-actuators-sensors/day-16-2-dc-motor-tilt/README.md)** · `Day 16 (variant)` · Arduino UNO (or compatible) · 2/5 · tilt switch, INPUT_PULLUP, fail-safe stop, PWM speed
- **43. [74HC595 Shift Register 8-LED Chaser](sketches/03-actuators-sensors/day-17-shift-register-8-led/README.md)** · `Day 17` · Arduino UNO (or compatible) · 3/5 · serial-in parallel-out, shiftOut(), bit masks, latch/clock/data
- **44. [DHT11 Temperature & Humidity on 16×2 LCD](sketches/03-actuators-sensors/day-20-dht11-lcd-weather/README.md)** · `Day 20` · Arduino UNO (or compatible) · 3/5 · DHT11 single-wire sensor, LiquidCrystal 4-bit mode, Celsius/Fahrenheit, sensor warm-up
- **45. [Potentiometer-Controlled Servo](sketches/03-actuators-sensors/day-24-servo-potentiometer/README.md)** · `Day 24` · Arduino UNO (or compatible) · 2/5 · Servo.write, analogRead, reverse linear mapping, constrain
- **46. [PIR Motion Intruder Alarm](sketches/03-actuators-sensors/day-31-pir-intruder-alarm/README.md)** · `Day 31` · Arduino UNO (or compatible) · 2/5 · PIR sensor, digital input, function decomposition, alarm output
- **47. [3-State DC Motor Controller (Forward / Stop / Reverse)](sketches/03-actuators-sensors/day-32-dc-motor-3state/README.md)** · `Day 32` · Arduino UNO (or compatible) · 3/5 · state machine, modulo counter, rising/falling edge, map analog → PWM
- **48. [4-Button Stepper Quarter/Half Turn](sketches/03-actuators-sensors/day-33-stepper-four-buttons/README.md)** · `Day 33` · Arduino UNO (or compatible) · 3/5 · Stepper.step, quarter/half revolution, 4-button control, INPUT_PULLUP

### Displays & Serial Protocols (`sketches/04-displays-comm/`)

9 sketches · difficulty 2–5 · about ~10 h · 4-bit HD44780 LCD, NEC IR remote, I2C SSD1306 OLED graphics, HC-SR04 ultrasonic, BMP085 pressure & barometric altimeter.

- **49. [First 16×2 LCD Message](sketches/04-displays-comm/day-18-lcd-hello/README.md)** · `Day 18` · Arduino UNO (or compatible) · 2/5 · LiquidCrystal, 4-bit parallel LCD, lcd.begin, setCursor / print
- **50. [Serial Calculator with LCD Output](sketches/04-displays-comm/day-19-lcd-calculator/README.md)** · `Day 19` · Arduino UNO (or compatible) · 3/5 · Serial.parseFloat, String operator, if / else if, divide-by-zero guard
- **51. [IR Remote Button Decoder](sketches/04-displays-comm/day-22-ir-remote-decoder/README.md)** · `Day 22` · Arduino UNO (or compatible) · 2/5 · IRremote.hpp, NEC command codes, IrReceiver.decode / resume, if / else chain
- **52. [IR Remote Motor Controller](sketches/04-displays-comm/day-23-ir-remote-motor/README.md)** · `Day 23` · Arduino UNO (or compatible) · 3/5 · IRremote.hpp, H-bridge motor control, pin conflict avoidance, remote command mapping
- **53. [Sweeping Ultrasonic Radar + Processing Plot](sketches/04-displays-comm/day-23-radar-processing/README.md)** · `Day 23` · Arduino UNO (or compatible) · 4/5 · HC-SR04 pulseIn, Servo sweep, distance formula, CSV serial protocol
- **54. [SSD1306 OLED Graphics Toolkit](sketches/04-displays-comm/day-34-oled-graphics-primitives/README.md)** · `Day 34` · Arduino UNO (or compatible) · 3/5 · I2C / Wire, Adafruit_SSD1306, frame buffer, invertDisplay
- **55. [OLED Ultrasonic Rangefinder (cm & inches)](sketches/04-displays-comm/day-35-oled-ultrasonic-rangefinder/README.md)** · `Day 35` · Arduino UNO (or compatible) · 3/5 · HC-SR04, button edge toggle, state flag, cm ↔ inches
- **56. [BMP085 Pressure & Temperature on OLED](sketches/04-displays-comm/day-36-bmp085-oled-weather/README.md)** · `Day 36` · Arduino UNO (or compatible) · 3/5 · BMP085 I2C sensor, Adafruit_BMP085, Pascals, OLED readout
- **57. [Barometric Altimeter with Exponential Smoothing](sketches/04-displays-comm/day-37-barometric-altimeter/README.md)** · `Day 37` · Arduino UNO (or compatible) · 5/5 · barometric formula, reference pressure, exponential moving average, I2C sensor fusion

### Embedded Graphics & Games (`sketches/05-matrix-games/`)

5 sketches · difficulty 2–5 · about ~8 h · UNO R4 WiFi 8×12 LED matrix, packed bitmaps, frame buffers, Pong, 5-level AI opponent with OLED HUD.

- **58. [LED Matrix Scrolling Name Banner](sketches/05-matrix-games/day-25-led-matrix-scrolling-text/README.md)** · `Day 25` · Arduino UNO R4 WiFi · 2/5 · Arduino_LED_Matrix, ArduinoGraphics, Font_5x7, textScrollSpeed
- **59. [LED Matrix Custom Bitmaps (Smiley & Heart)](sketches/05-matrix-games/day-26-led-matrix-bitmaps/README.md)** · `Day 26` · Arduino UNO R4 WiFi · 2/5 · bit-packed frame, uint32_t bitmap, loadFrame, frame animation
- **60. [Bouncing Ball Frame-Buffer Animation](sketches/05-matrix-games/day-27-bouncing-ball/README.md)** · `Day 27` · Arduino UNO R4 WiFi · 3/5 · 2D frame buffer, byte frame[8][12], renderBitmap, velocity inversion
- **61. [Pong on the LED Matrix (2 Buttons + Buzzer)](sketches/05-matrix-games/day-28-pong-game/README.md)** · `Day 28` · Arduino UNO R4 WiFi · 4/5 · game loop, paddle collision, score & lives, tone() sound effects
- **62. [AI Ping Pong — 5-Level Game with OLED HUD](sketches/05-matrix-games/day-28-1-ai-ping-pong-oled/README.md)** · `Day 28.1` · Arduino UNO R4 WiFi · 5/5 · AI opponent, state machine, millis() debouncing, 5 difficulty levels

### IoT, Touch & Capstones (`sketches/06-iot-capstones/`)

9 sketches · difficulty 3–5 · about ~12 h · WiFiS3 UDP control, capacitive touch, HSV/NeoPixel fades, ESP32-CAM web stream, radar & asteroid simulators.

- **63. [WiFi UDP Single-Intensity RGB LED](sketches/06-iot-capstones/day-38-wifi-udp-led/README.md)** · `Day 38` · Arduino UNO R4 WiFi · 4/5 · WiFiS3, WiFiUDP, UDP server, packet parsing
- **64. [WiFi UDP Full RGB LED (r,g,b)](sketches/06-iot-capstones/day-39-wifi-udp-rgb/README.md)** · `Day 39` · Arduino UNO R4 WiFi · 4/5 · WiFiS3, WiFiUDP, CSV packet parsing, constrain()
- **65. [WiFi UDP RGB LED — Cleaned-Up Revision](sketches/06-iot-capstones/day-40-wifi-udp-rgb-clean/README.md)** · `Day 40` · Arduino UNO R4 WiFi · 4/5 · WiFiS3, WiFiUDP, String parsing, indexOf / substring
- **66. [Capacitive-Touch Rainbow on Built-in NeoPixel](sketches/06-iot-capstones/day-42-r4-touch-rainbow-neopixel/README.md)** · `Day 42` · Arduino UNO R4 WiFi · 3/5 · touchRead(), Adafruit_NeoPixel, ColorHSV / gamma32, millis() timer
- **67. [Touch-Activated RGB Hue Cycle (No Library)](sketches/06-iot-capstones/day-43-r4-touch-rgb-hue/README.md)** · `Day 43` · Arduino UNO R4 WiFi · 3/5 · manual RGB colour wheel, PWM, touchRead, modulo counter
- **68. [Touch Rainbow with Smooth Fade-Out](sketches/06-iot-capstones/day-44-r4-touch-fade-rainbow/README.md)** · `Day 44` · Arduino UNO R4 WiFi · 4/5 · fade in / fade out, millis() state timer, brightness slew rate, NeoPixel HSV
- **69. [ESP32-CAM WiFi Camera Web Server](sketches/06-iot-capstones/esp32-cam-web-server/README.md)** · `ESP32-CAM module` · AI-Thinker ESP32-CAM · 5/5 · esp_camera, PSRAM detection, OV2640/OV3660 tuning, camera web server
- **70. [Hackathon 2 — Planetary Defense Radar](sketches/06-iot-capstones/hackathon-2-planetary-defense-radar/README.md)** · `Hackathon 2` · Arduino UNO (or compatible) · 5/5 · sensor fusion, HC-SR04, Servo sweep, 28BYJ-48 stepper
- **71. [Hackathon — Asteroid Impact Simulator](sketches/06-iot-capstones/hackathon-asteroid-impact-sim/README.md)** · `Hackathon` · Arduino UNO (or compatible) · 5/5 · multi-sensor UI, smoothRead averaging, map / pow intensity curve, WS2812 colour ramp


## Capstone showcase picks for a GitHub portfolio

If you want a concise demo reel rather than all 71 builds, these five show the widest range of skills:

1. `day-23-radar-processing` with `visualizers/Radar_Processing_Visual.pde`: a sensor, a serial protocol and a desktop visualisation.
2. `day-37-barometric-altimeter`: I2C sensor fusion, a physics formula, exponential smoothing and an OLED UI.
3. `day-28-1-ai-ping-pong-oled`: a 600-line game with a 5-level opponent, non-blocking debounce and an OLED fallback.
4. `hackathon-asteroid-impact-sim`: analogue inputs, an energy model, a WS2812 colour ramp, buzzer alerts, an OLED dashboard.
5. `esp32-cam-web-server`: WiFi, camera PSRAM configuration and a live HTTP/MJPEG stream.
