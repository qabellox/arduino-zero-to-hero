# Engineering review — `arduino-zero-to-hero`

A code review of this repository as an **admissions portfolio artefact**: what was
risky, what was wrong, what was missing, and what has been fixed. Written to be read
by someone evaluating the engineering, not just the electronics.

Reviewed at commit `56ebea9` (the state the repository was in before this pass);
everything marked **Fixed** below is in the working tree, verified by the automated
suite described at the end.

---

## 1. Correctness bugs that produced wrong behaviour on real hardware

These are the ones that matter: each silently produced a result that looked plausible.

### 1.1 `analogWrite()` on pins with no PWM timer — **Fixed**

| Where | What was wrong |
|---|---|
| `sketches/02-analog-pwm-serial/day-9-7-ldr-rgb-nightlight` | RGB channels on A1/A2/A3 (analog-header pins, no timer) |
| `sketches/06-iot-capstones/day-40-wifi-udp-rgb-clean` | one channel on a non-PWM pin |
| `sketches/06-iot-capstones/day-43-r4-touch-rgb-hue` | one channel on a non-PWM pin |

`analogWrite()` compiles on *every* pin. On a pin without a timer it degrades to
`digitalWrite(pin, value > 127)`, so the code runs happily and the LED simply stops
dimming. Anyone rebuilding the project sees a blink where the README promises a
gradient — the worst kind of bug in a teaching repository, because it teaches the
wrong thing.

The fix moves the channels to **D3, D5, D6, D9, D10, D11** (the only PWM pins on both
the classic UNO and the UNO R4 WiFi), updates `wiring.json`, the schematic and the
README pin tables together, and — more importantly — `tools/qa.py` now **fails the
build** when a documented `analogWrite()` targets a timer-less pin. The root cause was
a wrong row in `WIRING_GUIDE.md` claiming "most digital pins" support PWM; that table
now states the real list and explains the failure mode.

### 1.2 `pulseIn()` with no timeout — **Fixed**

`day-23-ir-remote-motor`, `day-35-oled-ultrasonic-rangefinder`,
`hackathon-2-planetary-defense-radar`.

The default timeout is one second. A missing echo (out of range, unplugged sensor,
wrong pin) therefore froze the entire sketch — buttons dead, display frozen — once per
loop iteration, forever. Each call now passes an explicit timeout (~30 ms, beyond the
HC-SR04's range) and the sketch handles "no echo" as a distinct state instead of
rendering `-0.00 cm`. QA rule `hardware.pulsein` enforces the timeout argument.

### 1.3 Unbounded/negative UDP indexing — **Fixed**

`day-38/39/40` treated `udp.read()`'s return value as a length without checking it:
`-1` on an empty packet meant a write to a negative index, `parsePacket()` was assumed
to succeed, and the buffer was printed without a NUL terminator. Now: `bytesRead <= 0`
returns early, the buffer is terminated explicitly, and the packet length is passed
alongside it.

### 1.4 `WiFi.begin()` with no failure path — **Fixed**

`day-38/39/40`, `esp32-cam-web-server`: an unreachable network hung `setup()` forever
with no message. Each now uses a bounded `connectWiFi(timeoutMs = 20000)` that reports
status and continues (or halts visibly) instead of blocking silently.

### 1.5 `findHeight(p0)` ignored its argument — **Fixed**

`day-37-barometric-altimeter`. The function re-read the sensor internally and computed
`pow(pH / p0)` from a *fresh* sample while the caller had already taken one, so the
"current altitude" and "smoothed altitude" on screen came from two different instants.
Worse, the low-pass filter was initialised to `0`, so the averaged reading started at
5 % of the true altitude and took about a minute to converge. The function now takes
`(p, p0)`, returns `0` for an invalid reference instead of NaN, and the EMA is seeded
with the first real sample.

### 1.6 `analogWrite()` without `pinMode(pin, OUTPUT)` — **Fixed**

`day-5-pwm-dimmable-led`, `day-30-dimmable-led-functions`. The core does set the mode
implicitly, so nothing broke — but the sketches taught "I don't need `pinMode`". Worse,
`day-5` originally called `pinMode(pinVal, OUTPUT)` on an uninitialised `float`
(`pinVal` is a brightness, not a pin), which corrupted pin 0; removing that call left
the PWM pin undeclared. Both sketches now declare the output in `setup()`, and
`hardware.pinmode` warns if a future sketch forgets.

### 1.7 Smaller correctness fixes — **Fixed**

- `day-20-dht11-lcd-weather`: pin table off-by-one against the sketch.
- `day-9-7`: the photoresistor divider read the wrong channel after the PWM move.
- `variants/`, `visualizers/Visual_Radar.pde`: unchecked array/range access.
- 18 project READMEs: `**Serial Monitor:**` line missing or stating the wrong baud rate.

---

## 2. Verifiability — the repository could not prove any of its own claims

**This was the most valuable gap, and it is now Fixed.**

Before this pass, `tools/qa.py` was ~150 lines of regex checks: balanced braces, links,
no `libraries/` folder. It never looked at a pin. So every claim in the READMEs — 71
projects, consistent pin maps, reproducible diagrams — was maintained by hand, and
§1.1 is exactly what happens when that is true.

The new suite is a rule engine over ten families (`python tools/qa.py --list`):

| Family | What it now proves |
|---|---|
| `structure` | manifest schema, `folder == slug == sketch.ino`, all four files per project, every file a README promises exists |
| `syntax` | balanced delimiters with comments/strings stripped first, `setup()`/`loop()`, LF endings, final newline |
| `metadata` | generated `.ino` header, README title, difficulty badge, stage index agree with `manifest.json` |
| `netlist` | `wiring.json` ⇄ README pin table ⇄ pins used in the sketch, resolved through `#define`s, `const` aliases, `A0`→100+n and library constructors (`Stepper`, `LiquidCrystal`, `DHT`, `NeoPixel`, `Servo`) |
| `hardware` | PWM capability of `analogWrite()` targets, `pulseIn()` timeout, guarded `udp.read()`, `pinMode` before driving a pin |
| `secrets` | no credential-like strings, no committed `secrets.h`, `secrets.example.h` required beside every WiFi sketch |
| `links` | every relative Markdown and image link resolves |
| `freshness` | README, ROADMAP, audit docs, stage indexes, the Pages site, all 71 schematics **and** the catalog↔`wiring.json` pin lists equal their generators |
| `docs` | the seven-section README skeleton present and in order; no dangling fragments; every "N lines" claim in `SHOWCASE.md` matches the sketch |
| `hygiene` | no vendored libraries, no build artefacts |

Findings carry three severities: `error`, `warning`, and `note` (informational, never
fails). `--strict` makes warnings fatal, and that is what CI runs.

Three analyser behaviours are deliberate and tested, because each one produced noise
that would have made the suite ignorable:

- only known library constructors are sniffed for pins — otherwise
  `Adafruit_SSD1306(128, 64, &Wire, -1)` reports pins 128/64/-1;
- `A4`/`A5` count as satisfied when the sketch uses `Wire` — they are the I2C bus,
  which no pin-level call ever names;
- a pin passed into a helper function (`analogRead(pin)` inside `smoothRead(int pin)`)
  is reported as a *note*, not an error: the analyser says what it cannot prove rather
  than guessing.

---

## 3. Missing tests — **Fixed**

There were none. There are now **72 tests** (`python -m pytest tests -q`), and they
target the things that actually break:

- `tests/test_schematic.py` — geometry invariants on the drawing engine: valid XML,
  `<title>`/`<desc>`/`role="img"` for accessibility, determinism, every documented pin
  drawn, **every coordinate inside the viewBox**, row spacing that leaves room for two
  text lines, long labels clipped, classification of 14 real component strings, series
  resistor detection, and that indexed parts (`Push button 1` vs `2`) are not merged.
- `tests/test_generated_artifacts.py` — every committed artefact equals its generator's
  output, and a regression guard that the audit numbers in `REPLICATION_AUDIT.md` are
  never regenerated as zeros (a real failure that happened during development).
- `tests/test_qa_rules.py` — the analyser itself: comment/string stripping preserves
  offsets, `#define` chain resolution, constructor pin tracing, dynamic-pin detection,
  board families, pin-string parsing, the PWM pin sets, plus an integration test that
  the whole repository passes its own QA.
- `tests/test_generators.py` — the document helpers, including the parts-line cleanup
  that stopped each README from repeating its own board name.

CI (`.github/workflows/qa.yml`) runs the tests, `qa.py --strict`, and all four
generators in `--check` mode on every push and PR.

---

## 4. Reproducibility and developer experience — **Fixed**

### 4.1 The documentation depended on a machine that no longer exists

`tools/build_docs.py` read the **original sketchbook** (`D:\Esp32\Arduino`) through an
`ARDUINO_SOURCE` environment variable. Run without it, it silently rewrote
`LIBRARIES.md` and `REPLICATION_AUDIT.md` with **zeros** — a documented, reproducible way
to destroy the audit. (I did exactly that while reviewing, then reverted.)

Fixed by freezing the facts in `tools/data/source_inventory.json` and generating from
that. `--capture` re-reads the source when it *is* available. A test now asserts the
audit still says `2,717 files` and never `0`.

### 4.2 No `--check` anywhere

Every generator (`build_docs.py`, `build_stage_indexes.py`, `build_site.py`,
`render_schematics.py`) now exposes `render()` + `main(--check)` and prints an
"OUT OF DATE" list with exit code 1. CI fails if a committed README, index, page or
schematic differs from what the generator produces.

### 4.3 Diagrams were text, not drawings — **Fixed**

The 71 "wiring diagrams" were tables of text inside SVG boxes. `tools/schematic.py`
now draws the circuit the way a connection diagram does:

- **the board is the board**: PCB outline, mounting holes, USB connector, barrel jack,
  the MCU with its notch and legs, the crystal, silkscreen — and the digital and
  analog/power header strips, with each used pin carried out of its own gold pad in
  the order it sits on the board;
- **each part is the part**: LED with anode triangle, cathode bar and emission
  arrows; IEC resistor with its value; SPST push button with a plunger; pot with a
  wiper arrow; piezo buzzer with sound waves; servo with its three-wire lead; HC-SR04
  with both transducers; 16x2 LCD with its 16-pin header; SSD1306 OLED with its I2C
  header; 74HC595 and ULN2003 as DIPs with pin 1 marked; 8x12 matrix with lit cells;
- **parts are identified**: reference designators (D1, R1, SW1, VR1, U2, DS1 …) and
  values (220 Ω, 16x2, DHT11, ULN2003) beside each symbol;
- **nets are coloured by function** — 5 V red, 3V3 orange, GND black, signals teal —
  and grounded rows end in an earth symbol.

Output is deterministic, 1040 px wide, dependency-free, and validated by the
geometry tests in §3 (every coordinate inside the viewBox, every documented pin
drawn, long labels clipped, spacing that fits two text lines).

### 4.4 The schematics did not preview — **Fixed**

Every README embedded the diagram as an SVG image reference. GitHub proxies Markdown
images through Camo, which does not serve SVG, and mobile/chat previews drop it
entirely, so the one image a builder needs was a broken icon — the SVGs themselves
were valid XML and rendered correctly in a browser.

Each project now ships `wiring.png` (1240 px wide, 64-colour palette, ~32 KB) which
the README embeds, with the SVG kept beside it as the vector source and linked from
the same paragraph. `tools/rasterize_schematics.py` regenerates the previews, its
`--check` mode verifies each PNG's dimensions against the SVG it came from without
needing Node, and `structure.artifacts` fails the build when a project is missing a
preview, when a PNG no longer matches its sheet, or when a README does not embed it.

### 4.5 The PNG preview was still the wrong shape — **Fixed**

Switching the embed to PNG fixed GitHub, but a raster file is still a binary that
must be *served* — a viewer that hands it back as a download, or a decoder that
dislikes palette PNGs, still shows nothing useful.

`docs/schematics.html` removes the failure mode instead of working around it: all
71 sheets are inlined as SVG markup inside one HTML page, so there is no image
request, no content type and no decoder between the reader and the drawing. It is
generated from the committed `wiring.svg` files (`tools/build_gallery.py`), gated by
`freshness.gallery` in QA and by 9 tests, published by GitHub Pages at
<https://qabellox.github.io/arduino-zero-to-hero/schematics.html>, and linked from
every project README ("Schematic not rendering?"), the root README and the site.

Three formats now cover three different failure modes, each documented where a
reader will meet it: `wiring.png` for a README, `wiring.svg` for a vector source,
the gallery page for anything that will not decode an image at all.

### 4.6 A page per project, and a schematic that answers back — **Fixed**

The gallery is the right way to *browse* 71 sheets and the wrong way to *look at one
circuit*: day 35 is a kilometre of scroll away from the top. Every project therefore
gets a page at the URL of its own folder —

<https://qabellox.github.io/arduino-zero-to-hero/sketches/01-digital-io/day-1-traffic-buttons/>

— generated by `tools/build_interactive.py` from the committed `wiring.json` and
`wiring.svg`, so a page cannot drift from the sheet it shows. The sheet is inlined as
markup; the page loads nothing from any other host. What makes it interactive is
derived from the same netlist, never hand-written per project:

* **press a control** (button, switch, pad, joystick, wiper) and the circuit closes —
  the net carries a marching current, the parts that sketch drives light up or move.
  The input→output map is read out of the sketch source (`digitalRead`/`digitalWrite`,
  including pin constants and `if`/`else` blocks), falls back to the netlist wording,
  and the page prints which rule produced it so a reader can check it against the code;
* **click an output** to energise it directly, for the sketches whose only input is a
  sensor read through a library;
* **hover or tab** to a net and that wire, its board pad and its pin-table row light up
  while the rest dims — that is how a circuit is traced;
* **drag a row** to move a part (its wires travel with it, because each row is one
  `<g>`), with "Reset layout" to put it back;
* every control is a focusable `role="button"` with `aria-pressed` and an `aria-live`
  status, `prefers-reduced-motion` stops the current animation, and with JavaScript
  off the drawing and the pin table are still complete.

Guarded by `structure.pages` in QA (page exists at the folder path, links its
own sheet, loads no external asset), by a reproducibility gate
(`tools/build_interactive.py --check`) and by 12 tests in
`tests/test_interactive.py`, including one that fails if any control on any of the 71
pages lights nothing, and one that fails if any output is unreachable.

### 4.7 Onboarding

New: **[QUICKSTART.md](QUICKSTART.md)** (install → pick a sketch → upload → a table of
the nine failures people actually hit), **[tools/README.md](tools/README.md)** (the data
flow, what needs the original sketchbook and what does not, every rule explained),
**[SECURITY.md](SECURITY.md)** (credential hygiene, private reporting, hardware-safety
rules), issue/PR templates that ask for the hardware claim, `.editorconfig`,
`requirements-dev.txt`, and a `CONTRIBUTING.md` that explains the five places a pin
lives.

---

## 5. What is still open (and why that is stated, not hidden)

| Item | Status |
|---|---|
| **Compile verification in CI** | `.github/workflows/compile.yml` compiles every sketch for the board in `manifest.json` using the AVR, Renesas-UNO and ESP32 cores. It is scheduled/manual, not yet a required check — the first green run needs network access to the board indexes, so it has not been observed passing here. Treat the "compiles" claim as *unverified by CI* until that run is green. |
| **Hardware verification** | No sketch has been re-flashed on a physical board during this pass. Every README states its board and the observability route (Serial output, LED behaviour); none claims a physical test that did not happen. |
| **Original sketchbook** | `tools/build_repo.py` still needs `ARDUINO_SOURCE` to regenerate the `.ino` files. Everything else works from committed data. |
| **`day-28-1-ai-ping-pong-oled`** (615 lines) | Reviewed line by line, no defects found; left alone deliberately rather than churned. |
| **Schematic fidelity** | The sheets are CAD-style *connection* diagrams, not EDA netlists. They do not replace a breadboard photo for a first-time builder; the README pin table remains the authoritative wiring source. |

---

## 6. How to verify this review

```bash
python -m pytest tests -q            # 72 tests
python tools/qa.py --strict          # 10 rule families over 71 projects
python tools/render_schematics.py --check
python tools/build_docs.py --check
python tools/build_stage_indexes.py --check
python tools/build_site.py --check
```

All six commands pass on the current tree. Each one fails loudly when the property it
checks is violated — that is the difference between this pass and the previous state,
where "it looks right" was the only available evidence.
