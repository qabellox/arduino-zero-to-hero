"""Generate the root portfolio documents from manifest.json + the audit inventory.

Usage
-----
    python tools/build_docs.py                 # rewrite README/ROADMAP/... in place
    python tools/build_docs.py --check         # verify the committed docs are in sync
    ARDUINO_SOURCE=D:\\Esp32\\Arduino python tools/build_docs.py --capture
                                               # refresh tools/data/source_inventory.json

The numbers about the *original* sketchbook (2,717 files, 135 duplicate clusters,
23 vendored library folders …) cannot be recomputed here: that folder is not part
of the repository. They are frozen in ``tools/data/source_inventory.json`` and
every document is rendered from them, so the docs stay deterministic and a stale
document is a test failure instead of a silent drift. Previously this script
rewrote the docs with zeros whenever ``ARDUINO_SOURCE`` was unset.
"""
import argparse
import collections
import copy
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from common import walk

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.environ.get("ARDUINO_SOURCE", "")
AUDIT_FILE = os.path.join(OUT, "tools", "data", "source_inventory.json")
manifest = json.load(open(os.path.join(OUT, "manifest.json"), encoding="utf-8"))


def compute_from_tree(src):
    """Recompute every tree-derived fact from a real sketchbook folder."""
    files = walk(src)
    audit = json.load(open(AUDIT_FILE, encoding="utf-8"))
    by_hash = collections.defaultdict(list)
    for rel, (size, digest) in files.items():
        by_hash[digest].append(rel)
    clusters = {h: v for h, v in by_hash.items() if len(v) > 1}
    audit["duplicates"] = {
        "unique_hashes": len(by_hash),
        "clusters": len(clusters),
        "redundant_files": sum(len(v) - 1 for v in clusters.values()),
        "redundant_bytes": sum(files[v[0]][0] * (len(v) - 1) for v in clusters.values()),
    }
    audit["source"]["files"] = len(files)
    lib_names = sorted({m.group(1) for r in files
                        for m in [re.search(r"(?:^|/)libraries/([^/]+)/", r)] if m})
    lib_files = [r for r in files if re.search(r"(?:^|/)libraries/", r)]
    audit["libraries"].update({
        "names": lib_names,
        "folders": len(lib_names),
        "files": len(lib_files),
        "bytes": sum(files[r][0] for r in lib_files),
        "examples": sum(1 for r in lib_files if r.lower().endswith(".ino")),
    })
    audit["ino"] = {
        "total": sum(1 for r in files if r.lower().endswith(".ino")),
        "canonical": len(manifest),
        "library_examples": audit["libraries"]["examples"],
        "nested_replica": audit["ino"].get("nested_replica", 0),
    }
    return audit


AUDIT = compute_from_tree(SRC) if SRC and os.path.isdir(SRC) else json.load(open(AUDIT_FILE, encoding="utf-8"))
DUP = AUDIT["duplicates"]
LIB = AUDIT["libraries"]
SRC_INFO = AUDIT["source"]
INO = AUDIT["ino"]
NESTED = AUDIT["nested_replica"]
SECRETS = AUDIT["secrets"]

SRC_FILES = f"{SRC_INFO['files']:,}"
REDUNDANT_FILES = f"{DUP['redundant_files']:,}"
REDUNDANT_BYTES = f"{DUP['redundant_bytes']:,}"
REDUNDANT_MB = f"{DUP['redundant_bytes'] / 2**20:.1f} MB"
UNIQUE_HASHES = f"{DUP['unique_hashes']:,}"
CLUSTERS = f"{DUP['clusters']}"
LIB_FILES = f"{LIB['files']:,}"
LIB_MB = round(LIB["bytes"] / 1e6)

STAGES = [
    ("01-digital-io", "Digital I/O & Decisions", "1–2", "Buttons, LEDs, pull-up/pull-down resistors, edge detection, switch debounce", "~4 h"),
    ("02-analog-pwm-serial", "Analog Input, PWM & Serial", "1–3", "ADC, voltage dividers, PWM dimming, for/while loops, String parsing, functions, arrays, passive/active buzzers, LDR", "~10 h"),
    ("03-actuators-sensors", "Actuators, Motors & Sensors", "1–3", "Servos, joystick, DC motors + H-bridge, stepper + ULN2003, 74HC595 shift register, DHT11, PIR", "~10 h"),
    ("04-displays-comm", "Displays & Serial Protocols", "2–5", "4-bit HD44780 LCD, NEC IR remote, I2C SSD1306 OLED graphics, HC-SR04 ultrasonic, BMP085 pressure & barometric altimeter", "~10 h"),
    ("05-matrix-games", "Embedded Graphics & Games", "2–5", "UNO R4 WiFi 8×12 LED matrix, packed bitmaps, frame buffers, Pong, 5-level AI opponent with OLED HUD", "~8 h"),
    ("06-iot-capstones", "IoT, Touch & Capstones", "3–5", "WiFiS3 UDP control, capacitive touch, HSV/NeoPixel fades, ESP32-CAM web stream, radar & asteroid simulators", "~12 h"),
]

def stage_table():
    rows = []
    for sid, title, diff, topics, hours in STAGES:
        n = sum(1 for m in manifest if m["stage"] == sid)
        rows.append(f"| [{sid}](sketches/{sid}/) | {title} | {n} | {diff} | {hours} | {topics} |")
    return "| Stage | Focus | Projects | Difficulty | Est. time | Topics |\n|---|---|---|---|---|---|\n" + "\n".join(rows)

def full_index():
    rows = []
    for m in manifest:
        concepts = ", ".join(m["concepts"][:3])
        libs = ", ".join(m["libraries"]) or "core only"
        rows.append(f"| {m['index']:02d} | [{m['title']}]({m['path']}/README.md) | {m['day']} | {m['board']} | {m['difficulty']}/5 | {concepts} | {libs} |")
    return "| # | Project | Original | Board | Difficulty | Concepts | Libraries |\n|---|---|---|---|---|---|---|\n" + "\n".join(rows)

def stage_sections():
    parts = []
    for sid, title, diff, topics, hours in STAGES:
        items = [m for m in manifest if m["stage"] == sid]
        parts.append(f"### {title} (`sketches/{sid}/`)\n\n{len(items)} sketches · difficulty {diff} · about {hours} · {topics}.\n")
        for m in items:
            parts.append(f"- **{m['index']:02d}. [{m['title']}]({m['path']}/README.md)** · `{m['day']}` · {m['board']} · {m['difficulty']}/5 · {', '.join(m['concepts'][:4])}")
        parts.append("")
    return "\n".join(parts)

index_table = full_index()

# ---- README.md ----
readme = f"""# Arduino Zero to Hero

Seventy-one Arduino sketches I wrote while learning physical computing, rebuilt so that
somebody else can read them, wire them and check them. Each one gets a cleaned-up sketch, a
pin map derived from its own code, a schematic drawn from the same netlist, and a page you
can press.

Three places to look:

- **[The interactive circuits](https://qabellox.github.io/arduino-zero-to-hero/sketches/01-digital-io/day-1-traffic-buttons/)** — start with Day 1. Press a button, the circuit closes, the LED it drives lights up.
- **[All 71 schematics on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html)** — inline SVG, nothing to download.
- **[The project site](https://qabellox.github.io/arduino-zero-to-hero/)** — search the catalogue by concept, component or board.

Adnan · Port Said, Egypt · [qabellox](https://github.com/qabellox)

## What is in here

|  |  |
|---|---|
| Sketches | {len(manifest)}, in six stages, difficulty 1 to 5 |
| Boards | Arduino UNO, Arduino UNO R4 WiFi, AI-Thinker ESP32-CAM |
| Per project | the `.ino`, a README with the pin map and step-by-step hookup, `wiring.json` (netlist), `wiring.svg` (vector sheet), `wiring.png` (raster preview) |
| Per project, live | a page where the drawing is interactive: press a control and the parts the sketch drives respond |
| Verification | `tools/qa.py` (10 rule families over every project) and a test suite, both run by CI on every push |

## One project, start to finish

`day-1-traffic-buttons` is the smallest complete example, and it shows how the pieces fit
together. The original sketch latched the red LED on and never turned it off; the version
here adds the missing `else` and says so in the project README. Its `wiring.json` lists six
nets, which is what draws the sheet, what feeds the interactive page and what the README pin
table is generated from. The page for it is
[here](https://qabellox.github.io/arduino-zero-to-hero/sketches/01-digital-io/day-1-traffic-buttons/),
the folder is [`sketches/01-digital-io/day-1-traffic-buttons/`](sketches/01-digital-io/day-1-traffic-buttons/).

## How the repository is put together

`manifest.json` is the single index: 71 entries with the stage, board, difficulty and
folder for each sketch. Everything else is generated from it and from the data beside each
sketch:

| Generator | Produces |
|---|---|
| `tools/render_schematics.py` | the 71 `wiring.svg` sheets, drawn from `wiring.json` |
| `tools/rasterize_schematics.py` | the 71 `wiring.png` previews |
| `tools/build_interactive.py` | the 71 pages under `docs/sketches/` |
| `tools/build_gallery.py` | `docs/schematics.html`, every sheet on one page |
| `tools/build_site.py` | `docs/index.html` |
| `tools/build_docs.py` | this README, ROADMAP, WIRING_GUIDE, LIBRARIES, HARDWARE, NOTICE, the audit |
| `tools/build_stage_indexes.py` | the six stage indexes |

Every generator has a `--check` mode and CI runs all of them, so a committed file that no
longer matches its source fails the build instead of quietly going stale. The pipeline is
described in [tools/README.md](tools/README.md).

## Check it yourself

```bash
python -m pytest tests -q      # unit and integration tests
python tools/qa.py --strict    # 10 rule families over all 71 projects
python tools/build_interactive.py --check   # generated pages match their sheets
```

`qa.py` checks the things that are easy to get wrong and hard to see: that a project folder,
its slug and its `.ino` agree; that the pin table matches the pins the sketch actually uses
(resolved through `#define`s and library constructors); that no `analogWrite()` lands on a pin
without PWM; that no credential was committed; that every relative link resolves. The full
rule list is in [tools/README.md](tools/README.md).

[`compile.yml`](.github/workflows/compile.yml) goes further, on a schedule: it installs the
AVR, Renesas and ESP32 cores plus the libraries in [LIBRARIES.md](LIBRARIES.md) and compiles
every sketch for the board named in `manifest.json`.

## Notes on the work

- [REVIEW.md](REVIEW.md) — what was wrong with the original sketches, what I changed, and what is still open.
- [DECISIONS.md](DECISIONS.md) — five engineering decisions, the alternatives I rejected, and what I would do differently.
- [REPLICATION_AUDIT.md](REPLICATION_AUDIT.md) — how the source folder was deduplicated, with hashes: {SRC_FILES} files audited against a byte-identical mirror, {REDUNDANT_FILES} redundant copies removed, {LIB['examples']} third-party library examples excluded, {SECRETS['files_sanitised']} credential files sanitised.

## Curriculum map

{stage_table()}

## Full project index

{index_table}

## Documentation

| Document | What it is for |
|---|---|
| [QUICKSTART.md](QUICKSTART.md) | the IDE, a first upload, and the nine things that usually go wrong |
| [ROADMAP.md](ROADMAP.md) | the order to build in, and which sketch introduces which concept |
| [WIRING_GUIDE.md](WIRING_GUIDE.md) · [HARDWARE.md](HARDWARE.md) | wiring practice, safety, and the parts list by stage |
| [LIBRARIES.md](LIBRARIES.md) | the libraries to install (none are vendored) |
| [OUTCOMES.md](OUTCOMES.md) · [PRESENTATION.md](PRESENTATION.md) | what the six stages teach, and a 10-minute talk track |
| [SHOWCASE.md](SHOWCASE.md) · [COMMUNITY_IMPACT.md](COMMUNITY_IMPACT.md) | five capstone systems, and a six-session workshop plan |
| [CONTRIBUTING.md](CONTRIBUTING.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) · [SECURITY.md](SECURITY.md) | how to contribute, community standards, credential and hardware safety |
| [CITATION.cff](CITATION.cff) · [LICENSE](LICENSE) · [NOTICE.md](NOTICE.md) | citation metadata, MIT licence for my work, upstream attributions |

## Before you plug anything in

Do not power a motor, a servo or a WS2812 strip from an Arduino I/O pin; use a supply sized
for the load and tie the grounds together. Do not commit WiFi credentials: `secrets.h` is
git-ignored, and each WiFi sketch ships a `secrets.example.h` to copy.

## Attribution

The sketches and the learning progression are mine. Third-party libraries are referenced by
name and never vendored, and keep their own licences. The `ESP32_CAM/` support files
(`app_httpd.cpp`, `camera_index.h`, `camera_pins.h`, `board_config.h`, `partitions.csv`) come
from the Espressif camera WebServer example; see [NOTICE.md](NOTICE.md).

This README is generated by `tools/build_docs.py` from `manifest.json` and the data beside
each sketch, which is why the tables stay in step with the folders.
"""

# ---- ROADMAP.md ----
roadmap = f"""# A-to-Z Arduino Learning Roadmap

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

{stage_sections()}

## Capstone showcase picks for a GitHub portfolio

If you want a concise demo reel rather than all 71 builds, these five show the widest range of skills:

1. `day-23-radar-processing` with `visualizers/Radar_Processing_Visual.pde`: a sensor, a serial protocol and a desktop visualisation.
2. `day-37-barometric-altimeter`: I2C sensor fusion, a physics formula, exponential smoothing and an OLED UI.
3. `day-28-1-ai-ping-pong-oled`: a 600-line game with a 5-level opponent, non-blocking debounce and an OLED fallback.
4. `hackathon-asteroid-impact-sim`: analogue inputs, an energy model, a WS2812 colour ramp, buzzer alerts, an OLED dashboard.
5. `esp32-cam-web-server`: WiFi, camera PSRAM configuration and a live HTTP/MJPEG stream.
"""

# ---- REPLICATION_AUDIT.md ----
audit = f"""# Replication Audit — Which Files Are Originals and Which Are Replicas

## 1. Source locations investigated

| Label | Path | Role |
|---|---|---|
| **A (canonical source)** | `D:\\Esp32\\Arduino` | Primary sketchbook used to build this repo |
| **B (full mirror)** | `D:\\flash memory\\Arduino` | Exact replica of A |
| Nearby replica C | `D:\\flash memory\\Adruino_Python\\Arduino IDE\\` | Contains `Day_38_WiFi_LED` + `Day_39_WIFI_RGB_LED` (WiFi lessons) |
| Nearby replica D | `D:\\flash memory\\Libraries\\Arduino\\` | 42 files, separate partial library copy |
| Nearby script copy E | `D:\\Arduino_Python` vs `D:\\flash memory\\Adruino_Python` | Python files (`Grades.py`, `import socket.py`) also duplicated |

## 2. A ↔ B: exact mirror proof

- **{SRC_FILES} files** in A and **{SRC_INFO['mirror_files']:,} files** in B.
- **{SRC_INFO['path_only_differences']}** path-only differences, **{SRC_INFO['size_differences']}** size differences, **{SRC_INFO['hash_differences']}** SHA-256 content differences.
- **Verdict:** `D:\\flash memory\\Arduino` is a complete byte-for-byte replica of `D:\\Esp32\\Arduino`, not a separate body of work. Nothing in this repo was copied twice from A and B.

## 3. Duplicates *inside* A

| Measure | Value |
|---|---|
| Total files | {SRC_FILES} |
| Unique SHA-256 hashes | {UNIQUE_HASHES} |
| Duplicate clusters | {CLUSTERS} |
| Redundant copies | {REDUNDANT_FILES} files / {REDUNDANT_BYTES} bytes (~{REDUNDANT_MB}) |

Where those redundant copies come from:

1. **Nested `Arduino/` sketchbook replica ({NESTED['files']} files, {NESTED['approx_bytes']/1e6:.1f} MB)** — contains 10 copied lessons (Days 22, 23, 24.1, 24, 25, 26, 27, 28.1, 28, 29), a duplicated `DHT_sensor_library-1.4.6` and a second `libraries/` tree.
   - **8 of the 10 lessons are byte-identical** to the top-level `Day_*` folders → dropped.
   - `Day_25_LED_Matrix` differs (different scrolling text + heart frame) → archived in [`variants/day25-pharmacy-scrolling-variant.ino`](variants/day25-pharmacy-scrolling-variant.ino).
   - `Day_28.1_AI_Ping_Pong` differs only by two blank lines (14,597 vs 14,594 bytes) → archived in [`variants/day28-ai-ping-pong-whitespace-variant.ino`](variants/day28-ai-ping-pong-whitespace-variant.ino).
2. **`libraries/` ({LIB_FILES} files, {LIB['bytes']:,} bytes, {LIB['folders']} library folders)** — third-party libraries with their own examples, `.html` docs, `.png` images, `.md5` checksums and `.map` files. **{LIB['examples']} `.ino` examples** live here; they are third-party sample code, not the learner's work, and are excluded from the portfolio (install via Library Manager instead — see [LIBRARIES.md](LIBRARIES.md)).
3. Extra duplicate `.ino`/`.h` pairs among library versions (e.g. `Adafruit_SSD1306` vs `Adafruit_SSD1306_EMULATOR`) account for the remaining clusters.

## 4. Classification of all {INO['total']} `.ino` files in A

| Category | Count | Disposition |
|---|---|---|
| Original user sketches (top-level `Day_*`, standalone, hackathons, ESP32-CAM) | **71** | **Canonical → polished into `sketches/`** |
| Nested `Arduino/` lesson copies | 10 | 8 exact duplicates dropped; 2 variants archived in `variants/` |
| Third-party library examples | {LIB['examples']} | Excluded (documented in `LIBRARIES.md`) |
| **Total** | **{INO['total']}** | |

Plus **2 Processing `.pde` sketches** (`Radar_Processing_Visual`, `Visual Radar`) — desktop companions to `Day_23_Radar` / `Hackathon-2`, preserved in [`visualizers/`](visualizers/).

## 5. Credentials found & sanitized

| Original file | Issue | Action |
|---|---|---|
| `Day_38_WiFi_LED/secrets.h`, `Day_39_WIFI_RGB_LED/secrets.h`, `Day_40_WIFI_RGB_LED_Improved/secrets.h` | Contain real `SSID` / `PASS` | Replaced by `secrets.example.h` in each sketch folder; `secrets.h` git-ignored |
| `ESP32_CAM/ESP32_CAM.ino` | Hardcoded `ssid` / `password` literals | Replaced by `#include "secrets.h"` + `secrets.example.h` |
| 5 `secrets.h` inside `libraries/` examples | Third-party example placeholders | Not copied into this repo |

**No real WiFi SSID or password appears anywhere in this repository.**

## 6. Reproducibility

The catalog and generator scripts live in `tools/` (run `python tools/build_repo.py` with `ARDUINO_SOURCE` pointing at the sketchbook root). They assert that the 71 catalog entries match the exact set of canonical original `.ino` files, apply the documented fixes only when the exact original text is present, and fail loudly if a fix target changes.
"""

# ---- WIRING_GUIDE.md ----
wiring = """# Hardware Wiring & Safety Guide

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
"""

# ---- LIBRARIES.md ----
libs_used = collections.defaultdict(list)
for m in manifest:
    for lib in m["libraries"]:
        libs_used[lib].append(f"[{m['title']}]({m['path']}/README.md)")
installed = LIB["names"]
lib_rows = "\n".join(f"| `{l}` | {len(libs_used[l])} | {', '.join(libs_used[l])} |" for l in sorted(libs_used))
libraries_doc = f"""# Libraries

**None of the {LIB['folders']} third-party library folders are vendored in this repo.** The original sketchbook carried {LIB_FILES} library files / ~{LIB_MB} MB (`.h`, `.cpp`, docs, images, `.md5`, `.map`, {LIB['examples']} example `.ino` files). Installing them through the Arduino Library Manager keeps this portfolio small and avoids redistributing third-party code under mixed licences.

## Install via Arduino IDE

**Tools → Manage Libraries…** → search the name below → **Install**. Built-in/core libraries need no installation.

| Library | Sketches using it | Projects |
|---|---|---|
{lib_rows}

## Original installed library folders (audit reference)

These {LIB['folders']} folders were present in `{SRC_INFO['canonical']}\\libraries\\` (and its nested `Arduino\\libraries\\` copy) and were excluded from the repository:

{', '.join('`' + x + '`' for x in installed)}

## Board packages required

| Board | Boards Manager package |
|---|---|
| Arduino UNO | *Arduino AVR Boards* (usually pre-installed) |
| Arduino UNO R4 WiFi | *Arduino UNO R4 Boards* (provides `WiFiS3`, `Arduino_LED_Matrix`, `ArduinoGraphics`, `touchRead`) |
| AI-Thinker ESP32-CAM | *esp32 by Espressif Systems* (provides `esp_camera`, `esp_http_server`, `WiFi.h`) |
| Processing visualizers | Processing 4 + the *Processing Serial* library |
"""

# ---- HARDWARE.md ----
parts_by_stage = {}
for sid, title, *_ in STAGES:
    parts = sorted(set(m.get("board", "") for m in manifest if m["stage"] == sid))
    parts_by_stage[sid] = parts
hardware = f"""# Hardware & Parts List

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
"""

# ---- NOTICE.md + .gitignore ----
notice = """# Notice & Licensing

- Original sketches, comments, READMEs, roadmap and audit: created by Adnan for the Arduino Zero to Hero portfolio.
- Third-party libraries are **not** included in this repository. Install them via Arduino IDE Library Manager; each retains its upstream licence.
- The following files inside `sketches/06-iot-capstones/esp32-cam-web-server/` originate from Espressif's ESP32-CAM `CameraWebServer` example and retain their upstream terms (Apache-2.0 / MIT as applicable upstream): `app_httpd.cpp`, `board_config.h`, `camera_index.h`, `camera_pins.h`, `partitions.csv`. They are included only because the original sketch depends on them at compile time.
- `visualizers/` contains Processing `.pde` sketches originally authored for the radar projects; Processing is © the Processing Foundation.
"""
gitignore = """# Local WiFi credentials — never commit
**/secrets.h
secrets.h

# Arduino / Processing build junk
*.hex
*.elf
*.bin
*.o
*.d
*.class
.DS_Store
Thumbs.db

# Generator workspace (absolute-path inventory & scratch)
build/
__pycache__/
*.pyc
"""

DOCS = [
    ("README.md", readme), ("ROADMAP.md", roadmap), ("REPLICATION_AUDIT.md", audit),
    ("WIRING_GUIDE.md", wiring), ("LIBRARIES.md", libraries_doc), ("HARDWARE.md", hardware),
    ("NOTICE.md", notice), (".gitignore", gitignore),
]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="verify the committed docs instead of writing them")
    ap.add_argument("--capture", action="store_true",
                    help="refresh tools/data/source_inventory.json from ARDUINO_SOURCE")
    args = ap.parse_args(argv)

    if args.capture:
        if not (SRC and os.path.isdir(SRC)):
            sys.exit("--capture needs ARDUINO_SOURCE to point at the original sketchbook folder")
        audit = copy.deepcopy(AUDIT)
        audit["duplicates"] = DUP
        with open(AUDIT_FILE, "w", encoding="utf-8", newline="\n") as f:
            json.dump(audit, f, indent=2, ensure_ascii=False)
            f.write("\n")
        print(f"wrote {os.path.relpath(AUDIT_FILE, OUT)}: {SRC_FILES} files, "
              f"{CLUSTERS} duplicate clusters, {LIB['folders']} library folders")
        return 0

    stale = []
    for name, content in DOCS:
        rendered = content.strip() + "\n"
        path = os.path.join(OUT, name)
        current = open(path, encoding="utf-8").read() if os.path.isfile(path) else ""
        if args.check:
            if current != rendered:
                stale.append(name)
            continue
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(rendered)

    if args.check:
        if stale:
            print("DOCS OUT OF DATE:")
            for name in stale:
                print(" -", name)
            print("Run: python tools/build_docs.py")
            return 1
        print(f"root docs OK: {len(DOCS)} files match the manifest + audit inventory")
        return 0

    print("Root docs written:", ", ".join(name for name, _ in DOCS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
