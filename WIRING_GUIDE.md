# Hardware Wiring & Safety Guide

## Golden rules

1. **Common ground:** whenever an external supply powers a motor, servo or LED strip, connect its GND to the Arduino GND. Without a shared ground, signals are meaningless and components can be damaged.
2. **Never draw motor/servo/strip current from an I/O pin.** Arduino pins supply ~20 mA recommended (40 mA absolute max on classic UNO). Use a driver (L298N, TB6612FNG, ULN2003) or a transistor/MOSFET with an external supply.
3. **Current-limit every LED:** 220 Ω for a standard 5 V red/green/yellow LED; ~100–150 Ω for blue/white; RGB LEDs need one resistor per channel.
4. **Polarity first:** LEDs (long leg = anode), electrolytic capacitors (striped leg = −), buzzers (+ marked), servos (brown = GND, red = 5 V, orange/yellow = signal).
5. **Level shifting:** HC-SR04 Echo outputs 5 V. On a 3.3 V-only board (plain ESP32, not the 5 V-tolerant UNO R4), use a 2:1 resistor divider (e.g. 2 kΩ / 1 kΩ) before the Echo pin.
6. **Input pins must never float:** use `INPUT_PULLUP` with the button wired to GND (reads `LOW` when pressed) or an external 10 kΩ pull-up / pull-down resistor.

## Board pin differences that matter

| Feature | Arduino UNO (ATmega328P) | Arduino UNO R4 WiFi | AI-Thinker ESP32-CAM |
|---|---|---|---|
| PWM (`analogWrite`) pins | **3, 5, 6, 9, 10, 11 only** | **3, 5, 6, 9, 10, 11 only** (A0 can also act as a true DAC) | LEDC channels — configure with `ledcAttach()` |
| Pins that look usable but are **not** PWM | 0, 1, 2, 4, 7, 8, 12, 13, A0–A5 | 0, 1, 2, 4, 7, 8, 12, 13, A1–A5 | any pin not attached to an LEDC channel |
| I2C (`Wire`) | A4 (SDA), A5 (SCL) | **SDA / SCL** pins | GPIO 14 (SDA) / GPIO 15 (SCL) typically, per board config |
| Built-in hardware | none | 8×12 LED matrix, NeoPixel on pin 48, touch pads T2/…, `WiFiS3` | Camera + PSRAM + WiFi |
| Logic level | 5 V | 5 V (3.3 V compatible inputs) | 3.3 V |
| `Servo.h` | works | works | use `ESP32Servo` instead |

### Why the PWM pin list matters

`analogWrite()` compiles on every pin, so a wrong pin is a *silent* bug: on a non-PWM pin the call degrades to `digitalWrite(pin, value > 127 ? HIGH : LOW)`, which turns a smooth fade into an on/off blink. Three sketches in this repository originally picked a pin from the analog header (A1/A2/A3) or pin 8 for an RGB channel; `python tools/qa.py` now fails the build when a documented `analogWrite()` targets a pin without a timer.

> Stage 05 (`day-25` … `day-28.1`) and `day-42` … `day-44` require an **Arduino UNO R4 WiFi** — they use `Arduino_LED_Matrix`, `ArduinoGraphics`, `touchRead()` and/or `WiFiS3.h` and will not compile on a classic UNO.

## Component hookup cheatsheet

| Component | Typical wiring in this repo |
|---|---|
| Push button (`INPUT_PULLUP`) | One side → input pin, other side → GND; pressed = `LOW` |
| Push button with external pull-up | Pin → button → GND **and** 10 kΩ from pin → 5 V; pressed = `LOW` |
| Push button with external pull-down | Button → 5 V → pin, 10 kΩ from pin → GND; pressed = `HIGH` |
| Potentiometer | Outer legs → 5 V and GND, wiper → `A0` |
| Photoresistor (LDR) | Voltage divider: 5 V → LDR → A0 → 10 kΩ → GND |
| Active buzzer | + → digital pin, − → GND; `digitalWrite(HIGH)` = ON |
| Passive buzzer | + → `tone()` pin, − → GND; requires a square wave (`tone()` or manual toggling) |
| 16×2 HD44780 LCD (4-bit) | RS 7, E 8, D4–D7 → 9–12; V0 → 10 kΩ contrast pot; LED+ via 220 Ω to 5 V |
| SSD1306 128×64 I2C OLED | VCC 5 V, GND, SDA (A4 on UNO / SDA on R4), SCL (A5 / SCL); address 0x3C (0x3D fallback) |
| HC-SR04 ultrasonic | VCC 5 V, GND, Trig → output pin, Echo → input pin; `distance = duration * 0.034 / 2` cm |
| DHT11 | VCC 5 V, GND, DATA → pin 2, 4.7 kΩ pull-up from DATA to 5 V (bare sensor) |
| BMP085 / BMP180 | I2C 0x77, shared SDA/SCL; use 3.3 V for a bare sensor |
| SG90 hobby servo | Signal → pin, power → external 5 V (≥1 A), GND shared |
| 28BYJ-48 + ULN2003 | IN1–IN4 → 4 pins in the exact order used in `Stepper(steps, p1,p2,p3,p4)`, external 5 V |
| DC motor + L298N / TB6612FNG | IN1/IN2 = direction, EN/PWM = speed, motor + battery on driver outputs |
| 74HC595 shift register | SER = data, SRCLK = clock, RCLK = latch; OE → GND, SRCLR → 5 V; 0.1 µF decoupling |
| WS2812 / NeoPixel strip | DIN via 330 Ω, external 5 V sized for all LEDs, 1000 µF across strip VCC/GND, common GND |

## Before you upload

- Select the correct **board** and **port** — several sketches pin a specific board (see each README).
- Close Serial Monitor before running the Processing visualizers in `visualizers/` (a COM port can only be opened once).
- For WiFi sketches, copy `secrets.example.h` → `secrets.h` and fill in your credentials; `secrets.h` is git-ignored.
