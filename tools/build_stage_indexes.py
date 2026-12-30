"""Write a README.md index inside each stage folder so every directory explains itself."""
import os, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
manifest = json.load(open(os.path.join(ROOT, "manifest.json"), encoding="utf-8"))
STAGES = [
    ("01-digital-io", "Stage 1 — Digital I/O & Decisions", "1–2", "~4 h",
     "Buttons, LEDs, pull-up/pull-down resistors, edge detection, switch debounce",
     "No prior electronics needed. Start here.",
     "Clean debounced toggle switch (`day-24-1-debounced-toggle`)"),
    ("02-analog-pwm-serial", "Stage 2 — Analog Input, PWM & Serial", "1–3", "~10 h",
     "ADC, voltage dividers, PWM dimming, for/while loops, String parsing, functions, arrays, active/passive buzzers, LDR",
     "Stage 1 (digitalRead / digitalWrite).",
     "Light-to-pitch theremin (`day-9-9-photo-buzzer-smoothed`) and grades sorter (`day-29-grades-calculator`)"),
    ("03-actuators-sensors", "Stage 3 — Actuators, Motors & Sensors", "1–3", "~10 h",
     "Servos, joystick, H-bridge DC motors, 28BYJ-48 stepper, 74HC595 shift register, DHT11, PIR motion sensor",
     "Stages 1–2, plus external 5 V supplies for motors/servos.",
     "DHT11 weather LCD (`day-20-dht11-lcd-weather`) and 3-state motor (`day-32-dc-motor-3state`)"),
    ("04-displays-comm", "Stage 4 — Displays & Serial Protocols", "2–5", "~10 h",
     "4-bit HD44780 LCD, NEC IR remote, I2C SSD1306 OLED graphics, HC-SR04 ultrasonic, BMP085 pressure and barometric altimeter",
     "Stages 1–3; read [WIRING_GUIDE.md](../../WIRING_GUIDE.md) for I2C and common ground.",
     "Sweeping radar + Processing plot (`day-23-radar-processing`) and altimeter (`day-37-barometric-altimeter`)"),
    ("05-matrix-games", "Stage 5 — Embedded Graphics & Games", "2–5", "~8 h",
     "Arduino UNO R4 WiFi 8×12 LED matrix, packed bitmaps, frame buffers, Pong, 5-level AI opponent with OLED HUD",
     "An **Arduino UNO R4 WiFi** board (built-in matrix / touch); Stages 1–4 logic.",
     "5-level AI Ping Pong (`day-28-1-ai-ping-pong-oled`, 615 lines)"),
    ("06-iot-capstones", "Stage 6 — IoT, Touch & Capstones", "3–5", "~12 h",
     "WiFiS3 UDP control, capacitive touch, HSV/NeoPixel fades, ESP32-CAM web stream, planetary radar and asteroid impact simulators",
     "Stages 1–5; copy `secrets.example.h` → `secrets.h` locally for any WiFi sketch.",
     "ESP32-CAM web streamer (`esp32-cam-web-server`) and Asteroid Impact Simulator (`hackathon-asteroid-impact-sim`)"),
]

for sid, title, diff, hours, topics, prereq, milestone in STAGES:
    items = [m for m in manifest if m["stage"] == sid]
    rows = "\n".join(
        f"| {m['index']:02d} | [{m['title']}]({m['slug']}/README.md) | [{m['slug']}/{m['slug']}.ino]({m['slug']}/{m['slug']}.ino) | {m['day']} | {m['board']} | {m['difficulty']}/5 |"
        for m in items)
    doc = f"""# {title}

> Part of [Arduino Zero to Hero](../../README.md) · Difficulty **{diff}** · Estimated **{hours}**
> Full course order and concept ladder: [ROADMAP.md](../../ROADMAP.md)

## What this stage teaches

{topics}.

**Prerequisites:** {prereq}
**Milestone build:** {milestone}

Every project folder below contains a `README.md` with the exact pin map, step-by-step hardware hookup, libraries, Serial Monitor usage and the fixes made to the original sketch — plus `wiring.svg` (wiring diagram), `wiring.json` (netlist) and the polished `.ino` code.

## Projects in this stage ({len(items)})

| # | Project (wiring + explanation) | Code | Original | Board | Difficulty |
|---|---|---|---|---|---|
{rows}

## Common rules

- Never power motors, servos or LED strips from an Arduino I/O pin — use an external supply and tie all grounds together. See [WIRING_GUIDE.md](../../WIRING_GUIDE.md).
- Install libraries via **Tools → Manage Libraries…** (list in [LIBRARIES.md](../../LIBRARIES.md)); no third-party libraries are vendored.
- Never commit `secrets.h`; use `secrets.example.h` where present.
"""
    with open(os.path.join(ROOT, "sketches", sid, "README.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(doc)
print("Wrote 6 stage index READMEs")
