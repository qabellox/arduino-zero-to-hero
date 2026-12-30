# Libraries

**None of the 23 third-party library folders are vendored in this repo.** The original sketchbook carried 2,505 library files / ~49 MB (`.h`, `.cpp`, docs, images, `.md5`, `.map`, 141 example `.ino` files). Installing them through the Arduino Library Manager keeps this portfolio small and avoids redistributing third-party code under mixed licences.

## Install via Arduino IDE

**Tools → Manage Libraries…** → search the name below → **Install**. Built-in/core libraries need no installation.

| Library | Sketches using it | Projects |
|---|---|---|
| `Adafruit BMP085 Library` | 2 | [BMP085 Pressure & Temperature on OLED](sketches/04-displays-comm/day-36-bmp085-oled-weather/README.md), [Barometric Altimeter with Exponential Smoothing](sketches/04-displays-comm/day-37-barometric-altimeter/README.md) |
| `Adafruit GFX Library` | 6 | [SSD1306 OLED Graphics Toolkit](sketches/04-displays-comm/day-34-oled-graphics-primitives/README.md), [OLED Ultrasonic Rangefinder (cm & inches)](sketches/04-displays-comm/day-35-oled-ultrasonic-rangefinder/README.md), [BMP085 Pressure & Temperature on OLED](sketches/04-displays-comm/day-36-bmp085-oled-weather/README.md), [Barometric Altimeter with Exponential Smoothing](sketches/04-displays-comm/day-37-barometric-altimeter/README.md), [AI Ping Pong — 5-Level Game with OLED HUD](sketches/05-matrix-games/day-28-1-ai-ping-pong-oled/README.md), [Hackathon — Asteroid Impact Simulator](sketches/06-iot-capstones/hackathon-asteroid-impact-sim/README.md) |
| `Adafruit NeoPixel` | 3 | [Capacitive-Touch Rainbow on Built-in NeoPixel](sketches/06-iot-capstones/day-42-r4-touch-rainbow-neopixel/README.md), [Touch Rainbow with Smooth Fade-Out](sketches/06-iot-capstones/day-44-r4-touch-fade-rainbow/README.md), [Hackathon — Asteroid Impact Simulator](sketches/06-iot-capstones/hackathon-asteroid-impact-sim/README.md) |
| `Adafruit SSD1306` | 6 | [SSD1306 OLED Graphics Toolkit](sketches/04-displays-comm/day-34-oled-graphics-primitives/README.md), [OLED Ultrasonic Rangefinder (cm & inches)](sketches/04-displays-comm/day-35-oled-ultrasonic-rangefinder/README.md), [BMP085 Pressure & Temperature on OLED](sketches/04-displays-comm/day-36-bmp085-oled-weather/README.md), [Barometric Altimeter with Exponential Smoothing](sketches/04-displays-comm/day-37-barometric-altimeter/README.md), [AI Ping Pong — 5-Level Game with OLED HUD](sketches/05-matrix-games/day-28-1-ai-ping-pong-oled/README.md), [Hackathon — Asteroid Impact Simulator](sketches/06-iot-capstones/hackathon-asteroid-impact-sim/README.md) |
| `ArduinoGraphics (built-in on R4)` | 4 | [LED Matrix Scrolling Name Banner](sketches/05-matrix-games/day-25-led-matrix-scrolling-text/README.md), [Bouncing Ball Frame-Buffer Animation](sketches/05-matrix-games/day-27-bouncing-ball/README.md), [Pong on the LED Matrix (2 Buttons + Buzzer)](sketches/05-matrix-games/day-28-pong-game/README.md), [AI Ping Pong — 5-Level Game with OLED HUD](sketches/05-matrix-games/day-28-1-ai-ping-pong-oled/README.md) |
| `Arduino_LED_Matrix (built-in on R4)` | 5 | [LED Matrix Scrolling Name Banner](sketches/05-matrix-games/day-25-led-matrix-scrolling-text/README.md), [LED Matrix Custom Bitmaps (Smiley & Heart)](sketches/05-matrix-games/day-26-led-matrix-bitmaps/README.md), [Bouncing Ball Frame-Buffer Animation](sketches/05-matrix-games/day-27-bouncing-ball/README.md), [Pong on the LED Matrix (2 Buttons + Buzzer)](sketches/05-matrix-games/day-28-pong-game/README.md), [AI Ping Pong — 5-Level Game with OLED HUD](sketches/05-matrix-games/day-28-1-ai-ping-pong-oled/README.md) |
| `DHT sensor library` | 1 | [DHT11 Temperature & Humidity on 16×2 LCD](sketches/03-actuators-sensors/day-20-dht11-lcd-weather/README.md) |
| `IRremote by Armin Joachimsmeyer` | 2 | [IR Remote Button Decoder](sketches/04-displays-comm/day-22-ir-remote-decoder/README.md), [IR Remote Motor Controller](sketches/04-displays-comm/day-23-ir-remote-motor/README.md) |
| `LiquidCrystal (built-in)` | 3 | [DHT11 Temperature & Humidity on 16×2 LCD](sketches/03-actuators-sensors/day-20-dht11-lcd-weather/README.md), [First 16×2 LCD Message](sketches/04-displays-comm/day-18-lcd-hello/README.md), [Serial Calculator with LCD Output](sketches/04-displays-comm/day-19-lcd-calculator/README.md) |
| `Servo (built-in)` | 6 | [Serial-Controlled Servo Angle](sketches/03-actuators-sensors/day-11-servo-from-serial/README.md), [Light-Tracking Servo (Sun Tracker)](sketches/03-actuators-sensors/day-11-2-servo-photoresistor/README.md), [2-Axis Joystick Pan-Tilt with Buzzer](sketches/03-actuators-sensors/day-11-4-joystick-two-servos/README.md), [Potentiometer-Controlled Servo](sketches/03-actuators-sensors/day-24-servo-potentiometer/README.md), [Sweeping Ultrasonic Radar + Processing Plot](sketches/04-displays-comm/day-23-radar-processing/README.md), [Hackathon 2 — Planetary Defense Radar](sketches/06-iot-capstones/hackathon-2-planetary-defense-radar/README.md) |
| `Stepper (built-in)` | 3 | [28BYJ-48 Stepper One Revolution per Press](sketches/03-actuators-sensors/day-14-stepper-28byj48/README.md), [4-Button Stepper Quarter/Half Turn](sketches/03-actuators-sensors/day-33-stepper-four-buttons/README.md), [Hackathon 2 — Planetary Defense Radar](sketches/06-iot-capstones/hackathon-2-planetary-defense-radar/README.md) |
| `WiFiS3 (built-in on R4 WiFi)` | 3 | [WiFi UDP Single-Intensity RGB LED](sketches/06-iot-capstones/day-38-wifi-udp-led/README.md), [WiFi UDP Full RGB LED (r,g,b)](sketches/06-iot-capstones/day-39-wifi-udp-rgb/README.md), [WiFi UDP RGB LED — Cleaned-Up Revision](sketches/06-iot-capstones/day-40-wifi-udp-rgb-clean/README.md) |
| `esp_camera, esp_http_server (ESP32 Arduino core — ESP32 boards package ≥ 2.0)` | 1 | [ESP32-CAM WiFi Camera Web Server](sketches/06-iot-capstones/esp32-cam-web-server/README.md) |

## Original installed library folders (audit reference)

These 23 folders were present in `D:\Esp32\Arduino\libraries\` (and its nested `Arduino\libraries\` copy) and were excluded from the repository:

`Adafruit_BMP085_Library`, `Adafruit_BMP085_Unified`, `Adafruit_BusIO`, `Adafruit_DMA_neopixel_library`, `Adafruit_GFX_Library`, `Adafruit_NeoPixel`, `Adafruit_SH110X`, `Adafruit_SSD1306`, `Adafruit_SSD1306_EMULATOR`, `Adafruit_SSD1306_Wemos_Mini_OLED`, `Adafruit_Unified_Sensor`, `ArduinoGraphics-1.1.4`, `DHT_sensor_library`, `DHT_sensor_library-1.4.6`, `ESP8266_and_ESP32_OLED_driver_for_SSD1306_displays`, `IRremote`, `IRremoteESP8266-2.8.6`, `NuSock`, `OLED_Display_SSD1306`, `R4HttpClient`, `RS_ThingSpeak`, `SSD1306wire`, `Toggle_Switch_My_Version`

## Board packages required

| Board | Boards Manager package |
|---|---|
| Arduino UNO | *Arduino AVR Boards* (usually pre-installed) |
| Arduino UNO R4 WiFi | *Arduino UNO R4 Boards* (provides `WiFiS3`, `Arduino_LED_Matrix`, `ArduinoGraphics`, `touchRead`) |
| AI-Thinker ESP32-CAM | *esp32 by Espressif Systems* (provides `esp_camera`, `esp_http_server`, `WiFi.h`) |
| Processing visualizers | Processing 4 + the *Processing Serial* library |
