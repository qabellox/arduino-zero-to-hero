# Hardware & Parts List

## Three boards across the course

| Stage(s) | Board | Why |
|---|---|---|
| 1–4, Hackathon 2 | **Arduino UNO** (ATmega328P) | 5 V logic, 6 PWM pins, classic `Servo`/`Stepper`/`LiquidCrystal`/`IRremote` ecosystem |
| 5, WiFi & touch sketches (Days 38–40, 42–44), Asteroid sim | **Arduino UNO R4 WiFi** | Built-in 8×12 LED matrix, NeoPixel (pin 48), capacitive touch (`T2`), `WiFiS3`, `ArduinoGraphics` |
| ESP32-CAM web server | **AI-Thinker ESP32-CAM** | OV2640/OV3660 camera, PSRAM, WiFi HTTP/MJPEG streaming |

> Many Stage 1–4 sketches also run on an UNO R4 WiFi, but Stage 5 and the `WiFiS3` / `touchRead` sketches **require** an R4 WiFi. The ESP32-CAM requires its own ESP32 core and a 5 V 2 A power supply.

## Shopping list (ordered by stage)

| Stage | Core parts |
|---|---|
| 01 Digital I/O & Decisions | UNO, breadboard, jumper wires, 3–4 LEDs, 220 Ω resistors, 3–4 push buttons, 10 kΩ resistors, tilt switch |
| 02 Analog, PWM & Serial | 10 kΩ potentiometers, LDRs, active + passive buzzers, common-cathode RGB LED, 220 Ω ×3 |
| 03 Actuators & Sensors | SG90 hobby servo, XY joystick module, L298N or TB6612FNG + DC motor, 28BYJ-48 + ULN2003, 74HC595, DHT11, HC-SR501 PIR, external 5 V supplies |
| 04 Displays & Protocols | 16×2 HD44780 LCD + 10 kΩ contrast pot, VS1838B IR receiver + NEC remote, 128×64 SSD1306 I2C OLED, HC-SR04, BMP085/BMP180 |
| 05 Matrix & Games | UNO R4 WiFi, 2–4 push buttons, passive buzzer, optional 128×64 SSD1306 OLED for AI Ping Pong |
| 06 IoT & Capstones | UNO R4 WiFi (RGB LED + pots + WS2812 strip + OLED), AI-Thinker ESP32-CAM + FTDI 3.3 V adapter + 5 V 2 A supply |

## Power budgeting notes

- **Servos:** SG90 ~500 mA stall → external 5 V ≥ 1 A per servo; two servos (Day 11.4) need ≥ 2 A.
- **28BYJ-48 stepper:** up to ~300 mA per coil phase → power through ULN2003 from external 5 V, never from the Arduino 5 V pin.
- **L298N / DC motor:** motor voltage is set by your battery pack; logic 5 V can come from the Arduino, but tie grounds.
- **WS2812 strip:** 16 pixels ≈ 1 A at full white; 1000 µF capacitor across VCC/GND and 330 Ω on DIN (Hackathon sim).
- **ESP32-CAM:** peaks > 500 mA during flash/capture → separate 5 V 2 A supply, not FTDI power.
