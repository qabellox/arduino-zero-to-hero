# 44. DHT11 Temperature & Humidity on 16×2 LCD

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 3 — Actuators, Motors & Sensors
> Original source: `Day_20_DHT_11_Sensor/Day_20_DHT_11_Sensor.ino` · Day 20 · Difficulty **3/5**

## What it does

Reads DHT11 humidity and temperature every 5 s and prints °C and °F on a 16×2 character LCD.

## What you learn

DHT11 single-wire sensor, LiquidCrystal 4-bit mode, Celsius/Fahrenheit, sensor warm-up

## Hardware required

- Arduino UNO (or compatible)
- DHT11 sensor (with 4.7 kΩ pull-up if bare), 16×2 HD44780 LCD, 10 kΩ contrast pot, 220 Ω backlight resistor

## Libraries

`DHT sensor library`, `LiquidCrystal (built-in)`
Headers in code: `DHT.h`, `LiquidCrystal.h`

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `2` | DHT11 DATA | DATA → pin 2; VCC → 5 V, GND → GND; 4.7 kΩ pull-up DATA→5 V |
| `7` | LCD RS | RS → pin 7; LCD VSS → GND, VDD → 5 V |
| `8` | LCD E | E → pin 8; V0 → 10 kΩ contrast pot wiper |
| `9` | LCD D4 | D4 → pin 9 |
| `10` | LCD D5 | D5 → pin 10 |
| `11` | LCD D6 | D6 → pin 11 |
| `12` | LCD D7 | D7 → pin 12; backlight LED+ via 220 Ω to 5 V, LED− → GND |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/03-actuators-sensors/day-20-dht11-lcd-weather/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-20-dht11-lcd-weather).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. DHT11: VCC → 5 V, GND → GND, DATA → pin 2 (add 4.7 kΩ DATA→5 V for a bare sensor).
2. LCD in 4-bit mode: RS → 7, E → 8, D4–D7 → 9–12; V0 to a 10 kΩ contrast potentiometer; backlight anode via 220 Ω to 5 V.
3. Wait 5 s for the DHT11 to stabilise; line 1 shows humidity, line 2 shows °C and °F.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-20-dht11-lcd-weather.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO (or compatible)** and the correct COM/port.
3. Compile and upload.

**Serial Monitor:** No Serial output — results go to the LCD.



## Polishing notes (changes from the original sketch)

- Fixed the pin table: every `Connect to` cell was describing the *previous* row's LCD pin (RS pointed at VSS/VDD, D4 pointed at D5, and the backlight note sat under D7), so the documented hookup did not match the sketch's `LiquidCrystal lcd(rs, en, d4, d5, d6, d7)` = 7, 8, 9, 10, 11, 12.
- Documented the DHT11 pull-up resistor, LCD contrast potentiometer and 5 s warm-up (`delay(timeDelay)` in setup).

