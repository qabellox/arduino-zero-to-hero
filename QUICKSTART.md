# Quick Start — from zero to a blinking board in 15 minutes

This is the short path. [README.md](README.md) explains the whole curriculum;
[HARDWARE.md](HARDWARE.md) and [WIRING_GUIDE.md](WIRING_GUIDE.md) explain the
electronics. Start here if you just want a sketch running.

## 1. Install the IDE (5 min)

1. Download the **Arduino IDE 2.x** from <https://www.arduino.cc/en/software>.
2. Plug the board in with a USB cable **that carries data** (some cables only charge).
3. **Tools → Board** selects your board, **Tools → Port** the serial port it appeared on.

Prefer the command line?

```bash
# Linux/macOS
curl -fsSL https://raw.githubusercontent.com/arduino/arduino-cli/master/install.sh | sh
arduino-cli core install arduino:avr            # classic UNO
arduino-cli core install arduino:renesas_uno    # UNO R4 WiFi
arduino-cli board list                          # find the port
```

## 2. Pick your first sketch

| You have | Start with | Then |
|---|---|---|
| Arduino UNO + LEDs/buttons | [Day 1 — Traffic Light](sketches/01-digital-io/day-1-traffic-buttons/README.md) | Stage 1 in order |
| Only the board and a USB cable | [Day 6.1 — For Loop Counter](sketches/02-analog-pwm-serial/day-6-1-for-loop-counter/README.md) | [Day 7.2 — Circle Area](sketches/02-analog-pwm-serial/day-7-2-circle-area/README.md) |
| Arduino UNO R4 WiFi | [Day 26 — Matrix Bitmaps](sketches/05-matrix-games/day-26-led-matrix-bitmaps/README.md) | [Day 28.1 — AI Ping Pong](sketches/05-matrix-games/day-28-1-ai-ping-pong-oled/README.md) |
| ESP32-CAM | [ESP32-CAM Web Server](sketches/06-iot-capstones/esp32-cam-web-server/README.md) | — |

## 3. Open, wire, upload (5 min)

Each project folder contains exactly four files:

```
day-1-traffic-buttons/
├── day-1-traffic-buttons.ino   ← open this in the IDE
├── README.md                   ← pin map, hookup steps, what the code does
├── wiring.png                  ← schematic sheet, previews anywhere (README, phone, chat)
├── wiring.svg                  ← the same sheet as vector source (zooms without blurring)
└── wiring.json                 ← machine-readable netlist (Wokwi/Tinkercad/Fritzing)
```

1. Read the project's `README.md` **pin map** and the schematic before touching a wire.
   If a preview will not open for you, every sheet is drawn on one page:
   <https://qabellox.github.io/arduino-zero-to-hero/schematics.html>.
2. Wire the circuit **with the board unplugged**, then plug it in.
3. Open the `.ino`, press **Upload** (→ button), then **Tools → Serial Monitor** at the
   baud rate printed in the README (usually 9600).

```bash
# command-line equivalent
arduino-cli compile --fqbn arduino:avr:uno sketches/01-digital-io/day-1-traffic-buttons
arduino-cli upload  --fqbn arduino:avr:uno -p /dev/ttyACM0 sketches/01-digital-io/day-1-traffic-buttons
arduino-cli monitor -p /dev/ttyACM0 -c baudrate=9600
```

## 4. Install the libraries a sketch needs

No third-party libraries are vendored — install them from **Tools → Manage Libraries…**
(the exact list per project is in [LIBRARIES.md](LIBRARIES.md)):

| Sketch family | Library (Library Manager name) |
|---|---|
| IR remote (Days 22–23) | `IRremote` by Armin Joachimsmeyer |
| OLED (Days 34–37, hackathons) | `Adafruit GFX Library`, `Adafruit SSD1306` |
| BMP085 altimeter (Days 36–37) | `Adafruit BMP085 Library` |
| DHT11 weather LCD (Day 20) | `DHT sensor library` by Adafruit |
| WS2812 / NeoPixel (Day 42, 44, asteroid sim) | `Adafruit NeoPixel` |
| Servo, Stepper, LiquidCrystal, Wire, SPI, EEPROM | built into the board package |

WiFi sketches need one extra local step:

```bash
cp sketches/06-iot-capstones/day-38-wifi-udp-led/secrets.example.h \
   sketches/06-iot-capstones/day-38-wifi-udp-led/secrets.h
# then edit SSID / PASS — secrets.h is git-ignored on purpose
```

## 5. If it does not work

| Symptom | Usual cause |
|---|---|
| `avrdude: programmer is not responding` | wrong port, or the wrong board selected |
| Board not in **Tools → Port** | charge-only USB cable, or missing CH340 driver (clone boards) |
| `fatal error: Adafruit_SSD1306.h: No such file` | library not installed — see step 4 |
| `fatal error: secrets.h: No such file` | copy `secrets.example.h` → `secrets.h` (step 4) |
| Sketch uploads but nothing moves | wiring/polarity — re-check the pin table against the schematic |
| OLED stays blank | try address `0x3D`; some modules are not `0x3C` |
| Servo jitters or the board resets | servo powered from the 5 V pin — use an external supply with common GND |
| Serial Monitor shows garbage | wrong baud rate — use the one in the project README |
| UNO R4 sketch will not build on a classic UNO | it needs the R4 (matrix, `WiFiS3`, `touchRead`) |

Still stuck? Open an issue with the sketch path, the full error text and a photo of
the wiring — see [CONTRIBUTING.md](CONTRIBUTING.md).
