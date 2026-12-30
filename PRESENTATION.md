# Presentation Kit — 10-Minute Portfolio Walkthrough

Prepared for a university project review. Everything cited here exists in this repository; no unverified claims, no hardware-dependent surprises.

## The one-sentence thesis

> "I took 44 days of self-taught Arduino experiments that had been copied into two identical mirrors, removed every replica, fixed the real compile and wiring bugs, and turned them into a 71-project, six-stage open curriculum where every sketch has a code-derived wiring guide and a documented verification audit."

## Slide-by-slide talk track (10 min + 5 min Q&A)

| # | Time | Slide / screen | What to say |
|---|---|---|---|
| 1 | 0:00–0:45 | Live site `qabellox.github.io/arduino-zero-to-hero/` | "This is an A-to-Z physical-computing portfolio: 71 projects, 6 stages, 3 boards, one consistent documentation standard." |
| 2 | 0:45–2:00 | [OUTCOMES.md](OUTCOMES.md) + [REPLICATION_AUDIT.md](REPLICATION_AUDIT.md) | "This is a real 44-day learning progression with a measurable proficiency ladder from first LED to ESP32-CAM — every outcome maps to specific projects. The first problem was hygiene: 2,717 files in `D:\Esp32\Arduino` and an exact 2,717-file mirror in `D:\flash memory\Arduino` — 0 SHA-256 differences. 135 duplicate clusters and 205 redundant copies inside one tree; 141 files were third-party library examples. I hashed everything and kept 71 distinct original works, archiving the only 2 non-identical variants." |
| 3 | 2:00–3:15 | [ROADMAP.md](ROADMAP.md) concept ladder | "The original Day numbers aren't a difficulty curve — Days 30–33 revisit basics with functions and state machines. I reordered by concept: digital I/O → analog/PWM/serial → actuators → displays/protocols → matrix graphics/games → WiFi and capstones." |
| 4 | 3:15–4:30 | Any sketch README, e.g. [day-23-ir-remote-motor](sketches/04-displays-comm/day-23-ir-remote-motor/README.md) | "Every README is generated from the code: exact pin map, step-by-step hookup, baud rate, libraries and a list of fixes. Example: the original used pin 4 for both the IR receiver and `dir1` of the motor driver — a hardware conflict I caught and moved to pin 6, then wired ONE/TWO/OFF to forward/reverse/stop." |
| 5 | 4:30–5:45 | [SHOWCASE.md](SHOWCASE.md) #1 & #2 | "Radar project: HC-SR04 + servo sweep → `angle,distance.` → Processing plot. Altimeter: BMP085 + barometric formula + 95%/5% smoothing filter on an OLED." |
| 6 | 5:45–7:00 | [SHOWCASE.md](SHOWCASE.md) #3 | "The largest build is 615 lines of AI Ping Pong on the UNO R4 WiFi: finite state machine, `millis()` debouncing, 5 AI levels, power-up effects, OLED HUD with graceful fallback if the display isn't attached." |
| 7 | 7:00–8:15 | [SHOWCASE.md](SHOWCASE.md) #4 & #5 + [COMMUNITY_IMPACT.md](COMMUNITY_IMPACT.md) | "Asteroid Impact Simulator and an ESP32-CAM MJPEG streamer. I also found three real `secrets.h` files and hardcoded WiFi credentials, replaced them with `secrets.example.h` and git-ignored `secrets.h`, and wrote a six-session, ~17-hour workshop plan with a parts budget and safety checklist so this can be taught in community workshops." |
| 8 | 8:15–10:00 | [tools/qa.py](tools/qa.py) + GitHub Actions badge | "CI reads all 71 projects on every push: ten rule families covering structure, syntax, metadata, netlists, hardware rules, secrets, links, freshness, docs and hygiene, plus the test suite. The netlist rules trace pins through `#define`s and library constructors, so a README pin table that disagrees with the sketch fails the build. The boundary is worth saying out loud: this is static verification, and no physical hardware test is claimed in CI." |

## Live demo options (pick 1–2, test on your own machine first)

1. **Zero-hardware demo:** open the [Pages site](https://qabellox.github.io/arduino-zero-to-hero/), filter the 71 projects by `OLED` or `UDP`, and open a README to show the pin table.
2. **Serial protocol demo:** upload `day-23-radar-processing` (HC-SR04 + servo), close Serial Monitor, run `visualizers/Radar_Processing_Visual.pde` in Processing with the right COM port — show live blips on the green sweep.
3. **Code-quality demo:** side-by-side the original `Day_11_Servos/Day_11_Servos.ino` (`co#include <Servo.h>`, stray `;`) with `sketches/03-actuators-sensors/day-11-servo-from-serial/day-11-servo-from-serial.ino`.
4. **Audit demo:** run `python tools/qa.py --strict` and `python -m pytest tests -q` live and show both passing.

## Anticipated questions — direct answers

| Question | Answer |
|---|---|
| "Did you write all 141 library examples?" | No. They are third-party examples from 23 installed library folders. They are explicitly excluded and documented in [LIBRARIES.md](LIBRARIES.md); libraries are installed via Library Manager. |
| "How do we know the deduplication is real?" | SHA-256 comparison of all 2,717 files in both mirrors (0 differences), plus 135 intra-tree clusters and exact disposition for all 222 `.ino` files: 71 canonical, 10 nested copies (8 dropped, 2 archived), 141 library examples. See [REPLICATION_AUDIT.md](REPLICATION_AUDIT.md). |
| "Were the sketches compiled or tested on hardware?" | Static QA only in this environment: balanced syntax, valid links, no credentials. Compile and bench-test each sketch on its stated board before demonstrating live; the READMEs state board and wiring precisely for that purpose. |
| "Why three different boards?" | Because the original learning journey spanned them: classic UNO for motors/sensors/displays, UNO R4 WiFi for the built-in 8×12 LED matrix, capacitive touch and `WiFiS3`, and ESP32-CAM for camera streaming. [HARDWARE.md](HARDWARE.md) maps every stage to its board. |
| "What is the community contribution?" | A free MIT-licensed curriculum built from my own 44-day learning progression: 71 code-derived wiring guides + SVG schematics, a published audit methodology, safety rules, credential hygiene templates and a six-session workshop plan. [OUTCOMES.md](OUTCOMES.md) maps every stage to the exact projects that demonstrate the proficiency reached; [COMMUNITY_IMPACT.md](COMMUNITY_IMPACT.md) is the adoption guide. |
| "Can this be cited?" | Yes — [CITATION.cff](CITATION.cff) gives GitHub's "Cite this repository" metadata. |

## Pre-presentation checklist

- [ ] Clone or open the repo locally; run `python tools/qa.py --strict` and `python -m pytest tests -q`, and confirm both pass.
- [ ] Install only the libraries you will demo (see [LIBRARIES.md](LIBRARIES.md)).
- [ ] Test the chosen live demo on the actual board and confirm COM port, baud rate and external power.
- [ ] Copy `secrets.example.h` → `secrets.h` locally for any WiFi demo; never display real credentials on screen.
- [ ] Have [SHOWCASE.md](SHOWCASE.md) and [REPLICATION_AUDIT.md](REPLICATION_AUDIT.md) open as backup tabs.
