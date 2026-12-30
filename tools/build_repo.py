"""Generate the Arduino Zero to Hero portfolio repo from the canonical sketches.

Reads D:\\Esp32\\Arduino (verified byte-identical mirror of D:\\flash memory\\Arduino),
applies per-sketch fixes + structured comments, and writes polished .ino + README.md
plus root roadmap/audit docs. Never modifies the source folders.
"""
import os, sys, re, json, shutil, glob, hashlib
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(__file__))
from catalogs import ENTRIES
from common import walk, canonical_sketches
from wiring_diagram import build_svg, build_netlist

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.environ.get("ARDUINO_SOURCE", "")
MIRROR = os.environ.get("ARDUINO_MIRROR", "")
SKETCHES = os.path.join(OUT, "sketches")
VARIANTS = os.path.join(OUT, "variants")
VISUALIZERS = os.path.join(OUT, "visualizers")

STAGES = {
    "01-digital-io": ("Stage 1 — Digital I/O & Decisions", "Buttons, LEDs, pull-ups, state changes, debouncing"),
    "02-analog-pwm-serial": ("Stage 2 — Analog Input, PWM & Serial", "Potentiometers, LDRs, PWM dimming, loops, functions, tone()"),
    "03-actuators-sensors": ("Stage 3 — Actuators, Motors & Sensors", "Servos, DC/stepper motors, joystick, shift register, DHT11, PIR"),
    "04-displays-comm": ("Stage 4 — Displays & Serial Protocols", "16x2 LCD, I2C OLED, IR remote, ultrasonic, barometric pressure"),
    "05-matrix-games": ("Stage 5 — Embedded Graphics & Games", "UNO R4 WiFi LED matrix, bitmaps, frame buffers, game state machines"),
    "06-iot-capstones": ("Stage 6 — IoT, Touch & Capstone Projects", "WiFiS3 UDP, NeoPixel/touch, ESP32-CAM, radar & impact simulators"),
}

def read_src(rel):
    p = os.path.join(SRC, rel.replace("/", "\\"))
    with open(p, "r", encoding="utf-8", errors="replace") as f:
        return f.read().replace("\r\n", "\n")

def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def parts_line(e):
    """Parts bullet for the "Hardware required" section.

    The catalogs sometimes repeat the board name inside the parts string, and the
    board already has its own bullet, so strip the duplicated prefix and start the
    remainder with a capital letter ("Arduino UNO R4 WiFi, RGB LED" -> "RGB LED").
    """
    parts = (e.get("parts") or "USB cable, breadboard, jumper wires").strip()
    board = e["board"]
    if parts.lower().startswith(board.lower()):
        parts = parts[len(board):].lstrip(" ,;-\u2013\u2014").strip()
    if parts.lower().startswith("only"):
        tail = parts[4:].strip(" \u2013\u2014-()")
        parts = ("No extra parts \u2014 " + tail) if tail else "No extra parts \u2014 everything needed is on the board"
    if not parts:
        parts = "USB cable, breadboard, jumper wires"
    return parts[0].upper() + parts[1:]


def build_header(e):
    lib_text = ", ".join(e.get("libraries", [])) or "none (Arduino core only)"
    concepts = ", ".join(e.get("concepts", []))
    pins = " | ".join(f"{p}: {c}" for p, c, _ in e.get("pins", [])[:8])
    lines = [
        "/*",
        "  ============================================================================",
        f"  Arduino Zero to Hero  |  {e['title']}",
        f"  Original sketch : {e['orig']}",
        f"  Day / module    : {e['day']}",
        f"  Stage           : {e['stage']}   |   Difficulty: {e['difficulty']}/5",
        f"  Target board    : {e['board']}",
        f"  Concepts        : {concepts}",
        f"  Libraries       : {lib_text}",
        "  ----------------------------------------------------------------------------",
        f"  {e['summary']}",
        f"  Pin map         : {pins}" if pins else "  Pin map         : none",
        "  Full wiring guide and theory: see README.md in this folder.",
        "  ============================================================================",
        "*/",
        "",
    ]
    return "\n".join(lines)

def polish_code(e, raw):
    code = raw
    if e.get("redact_credentials"):
        pattern = r'const char \*ssid = "[^"]*";\s*const char \*password = "[^"]*";'
        replacement = ('#include "secrets.h"  // copy secrets.example.h -> secrets.h and add your own credentials\n\n'
                       'const char *ssid = SSID;\nconst char *password = PASS;')
        code, n = re.subn(pattern, replacement, code, count=1)
        if n != 1:
            raise RuntimeError("Credential redaction target not found in " + e["orig"])
    for old, new in e.get("fixes", []):
        if old not in code:
            raise RuntimeError(f"Fix target not found in {e['orig']}: {old[:100]!r}")
        code = code.replace(old, new, 1)
    # Normalize trailing whitespace and collapse >2 blank lines
    code = "\n".join(line.rstrip() for line in code.split("\n"))
    code = re.sub(r"\n{3,}", "\n\n", code)
    # Add setup/loop section banners if absent
    if "void setup()" in code and "// ---- setup" not in code:
        code = re.sub(r"(?m)^void setup\(\)", "// ---------- setup(): runs once at power-on / reset ----------\nvoid setup()", code, count=1)
    if "void loop()" in code and "// ---- loop" not in code:
        code = re.sub(r"(?m)^void loop\(\)", "// ---------- loop(): runs forever ----------\nvoid loop()", code, count=1)
    return build_header(e) + code.rstrip() + "\n"

def build_readme(e, index, polished_code):
    stage_title, stage_desc = STAGES[e["stage"]]
    libs = e.get("libraries", [])
    lib_line = ", ".join(f"`{l}`" for l in libs) if libs else "None beyond the Arduino core"
    headers = re.findall(r'^\s*#include\s*[<"]([^>"]+)[>"]', polished_code, re.M)
    header_line = "\nHeaders in code: " + ", ".join(f"`{h}`" for h in headers) if headers else ""
    concepts = ", ".join(e.get("concepts", []))
    pin_rows = "\n".join(f"| `{p}` | {c} | {w} |" for p, c, w in e.get("pins", []))
    if not pin_rows:
        pin_rows = "| — | — | No external electrical connections |"
    wiring = "\n".join(f"{i}. {step}" for i, step in enumerate(e.get("wiring", []), 1))
    fixes = "\n".join(f"- {n}" for n in e.get("polish_notes", [])) or "- Added structured header and section comments; whitespace normalized."
    variant = ""
    if e.get("variant"):
        variant = f"\n## Previous / alternate version\n\n{e['variant']}\n"
    extra = ""
    if e.get("support_files"):
        extra = "\n## Additional files in this folder\n\n" + "\n".join(f"- `{f}` — {d}" for f, d in e["support_files"])
    secrets_step = ("3. Copy `secrets.example.h` → `secrets.h` and fill in your own WiFi credentials. **Never commit real credentials.**\n"
                    if e.get("wifi") else "")
    _expected = e.get("expected_result", "").strip()
    expected_block = f"\n\n**Expected result:** {_expected}" if _expected else ""
    upload_no = "4" if e.get("wifi") else "3"
    uses_serial = "Serial.begin" in polished_code
    upload_tail = ", then open Serial Monitor." if uses_serial else "."
    high_power = any(k in (e.get("parts", "") + " ".join(e.get("wiring", []))).lower()
                     for k in ("motor", "servo", "ws2812", "neopixel", "strip", "uln2003", "l298n", "tb6612", "external 5 v"))
    safety_note = ("> **Safety:** power motors, WS2812 strips and high-current loads from an external supply sized for the load, never from an Arduino I/O pin. Tie all grounds together (Arduino GND ↔ external supply GND). Double-check polarity before powering."
                   if high_power else
                   "> **Safety:** check LED polarity and resistor values before powering the circuit.")
    serial = e.get("serial_usage", "No Serial Monitor input required; open it at the baud rate in `setup()` to view debug output.")
    return f"""# {index:02d}. {e['title']}

> Part of [Arduino Zero to Hero](../../../README.md) — {stage_title}
> Original source: `{e['orig']}` · {e['day']} · Difficulty **{e['difficulty']}/5**

## What it does

{e['summary']}

## What you learn

{concepts}

## Hardware required

- {e['board']}
- {parts_line}

## Libraries

{lib_line}{header_line}

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
{pin_rows}

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/{e['stage']}/{e['slug']}/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#{e['slug']}).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

{wiring}

{safety_note}

## Upload & run

1. Open `{e['slug']}.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → {e['board']}** and the correct COM/port.
{secrets_step}{upload_no}. Compile and upload{upload_tail}

**Serial Monitor:** {serial}{expected_block}

## Polishing notes (changes from the original sketch)

{fixes}
{variant}{extra}
"""

def main():
    # validate catalog
    origs = [e["orig"] for e in ENTRIES]
    dupes = [k for k, v in Counter(origs).items() if v > 1]
    assert not dupes, f"Duplicate catalog entries: {dupes}"
    slugs = [e["slug"] for e in ENTRIES]
    assert len(set(slugs)) == len(slugs), "Duplicate slugs"
    assert SRC and os.path.isdir(SRC), (
        "Set ARDUINO_SOURCE to the root of the original Arduino sketchbook, e.g. "
        "$env:ARDUINO_SOURCE='<path-to-sketchbook>'; python tools\\build_repo.py")
    expected = set(canonical_sketches(walk(SRC)))
    missing = expected - set(origs)
    extra = set(origs) - expected
    assert not missing and not extra, f"Catalog mismatch. Missing: {missing}, Extra: {extra}"
    assert all(e["stage"] in STAGES for e in ENTRIES)

    if os.path.exists(SKETCHES):
        shutil.rmtree(SKETCHES)
    os.makedirs(VARIANTS, exist_ok=True)
    os.makedirs(VISUALIZERS, exist_ok=True)

    ordered = sorted(ENTRIES, key=lambda e: (list(STAGES).index(e["stage"]), e["order"]))
    manifest = []
    for idx, e in enumerate(ordered, 1):
        folder = os.path.join(SKETCHES, e["stage"], e["slug"])
        os.makedirs(folder, exist_ok=True)
        raw = read_src(e["orig"])
        polished = polish_code(e, raw)
        ino_path = os.path.join(folder, e["slug"] + ".ino")
        with open(ino_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(polished)
        with open(os.path.join(folder, "README.md"), "w", encoding="utf-8", newline="\n") as f:
            f.write(build_readme(e, idx, polished))
        headers = re.findall(r'^\s*#include\s*[<"]([^>"]+)[>"]', polished, re.M)
        with open(os.path.join(folder, "wiring.svg"), "w", encoding="utf-8", newline="\n") as f:
            f.write(build_svg(e))
        with open(os.path.join(folder, "wiring.json"), "w", encoding="utf-8", newline="\n") as f:
            json.dump(build_netlist(e, headers), f, indent=2, ensure_ascii=False)
            f.write("\n")
        manifest.append({
            "index": idx, "slug": e["slug"], "title": e["title"], "orig": e["orig"],
            "stage": e["stage"], "day": e["day"], "board": e["board"],
            "difficulty": e["difficulty"], "concepts": e["concepts"],
            "libraries": e.get("libraries", []), "path": os.path.relpath(folder, OUT).replace("\\", "/"),
        })

    # ESP32_CAM support files
    cam_src = os.path.join(SRC, "ESP32_CAM")
    cam_dst = next(os.path.join(SKETCHES, e["stage"], e["slug"]) for e in ordered if e["slug"] == "esp32-cam-web-server")
    for fn in ["app_httpd.cpp", "board_config.h", "camera_index.h", "camera_pins.h", "partitions.csv"]:
        shutil.copy2(os.path.join(cam_src, fn), os.path.join(cam_dst, fn))
    with open(os.path.join(cam_dst, "secrets.example.h"), "w", encoding="utf-8", newline="\n") as f:
        f.write('#define SSID "YOUR_WIFI_NAME"\n#define PASS "YOUR_WIFI_PASSWORD"\n')

    # Variants: the two non-identical nested copies
    for src_rel, dst_name, note in [
        ("Arduino/Day_25_LED_Matrix/Day_25_LED_Matrix.ino", "day25-pharmacy-scrolling-variant.ino",
         "Alternate Day 25 sketch from the nested `Arduino/` replica: same UNO R4 WiFi matrix API, uses a heart bitmap plus scrolling text \"Welcome to Qabeel's Pharmacy\"."),
        ("Arduino/Day_28.1_AI_Ping_Pong/Day_28.1_AI_Ping_Pong.ino", "day28-ai-ping-pong-whitespace-variant.ino",
         "Nested `Arduino/` copy of Day 28.1 AI Ping Pong; differs only by two blank lines (14,594 vs 14,597 bytes). Kept for audit completeness, not required to compile."),
    ]:
        with open(os.path.join(VARIANTS, dst_name), "w", encoding="utf-8", newline="\n") as f:
            f.write("/* VARIANT (not canonical) — " + note + " */\n" + read_src(src_rel))
    with open(os.path.join(VARIANTS, "README.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# Alternate versions (audit copies)\n\nThese are the only two nested `Arduino/` sketches that were **not** byte-identical to their top-level counterparts. They are preserved here as reference so no work is lost; the canonical, polished versions live under `sketches/`.\n\n1. `day25-pharmacy-scrolling-variant.ino` — different scrolling text + heart frame (real code variation).\n2. `day28-ai-ping-pong-whitespace-variant.ino` — two extra blank lines only.\n\nSee [REPLICATION_AUDIT.md](../REPLICATION_AUDIT.md) for the full deduplication evidence.\n")

    # Processing visualizers
    for src_rel, dst in [
        ("Radar_Processing_Visual/Radar_Processing_Visual.pde", "Radar_Processing_Visual.pde"),
        ("Visual Radar/sketch_250814a.pde", "Visual_Radar.pde"),
        ("Visual Radar/sketch.properties", "sketch.properties"),
    ]:
        shutil.copy2(os.path.join(SRC, src_rel.replace("/", "\\")), os.path.join(VISUALIZERS, dst))
    with open(os.path.join(VISUALIZERS, "README.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("""# Serial radar visualizers (Processing)

Companion desktop sketches for `Day_23_Radar` and `Hackathon-2`. Both Arduino sketches print `angle,distance.` over Serial at 9600 baud; these Processing sketches read that stream and draw a sweeping radar display.

## How to run

1. Compile and upload `Day_23_Radar` (or `Hackathon-2`) to your Arduino and leave it connected by USB.
2. Close the Arduino Serial Monitor (only one program can hold the COM port).
3. Open `Radar_Processing_Visual.pde` (or `Visual_Radar.pde`) in Processing 4 with the **Processing Serial** library installed.
4. Change `"COM3"` in `setup()` to your Arduino's port (Tools → Port in Arduino IDE).
5. Run the sketch. You should see a green sweep and red blips for objects within 40 cm.

`sketch.properties` belongs to `Visual_Radar.pde` (Processing 4 project metadata).
""")

    with open(os.path.join(OUT, "manifest.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(manifest, f, indent=2)

    # static QA
    issues = []
    for item in manifest:
        p = os.path.join(OUT, item["path"], item["slug"] + ".ino")
        txt = open(p, encoding="utf-8").read()
        token = re.compile(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|/\*.*?\*/|//[^\n]*', re.S)
        body = token.sub(lambda m: m.group(0) if m.group(0)[0] in ('"', "'") else "", txt)
        for a, b in [("{", "}"), ("(", ")"), ("[", "]")]:
            if body.count(a) != body.count(b):
                issues.append(f"{item['slug']}: unbalanced {a}{b} ({body.count(a)} vs {body.count(b)})")
        if not os.path.exists(os.path.join(OUT, item["path"], "README.md")):
            issues.append(f"{item['slug']}: missing README")
    print(f"Generated {len(manifest)} canonical sketches across {len(STAGES)} stages.")
    by_stage = Counter(m["stage"] for m in manifest)
    for s in STAGES:
        print(f"  {s}: {by_stage[s]}")
    if issues:
        print("STATIC QA ISSUES:")
        for i in issues: print("  -", i)
        sys.exit(1)
    print("Static QA: all braces/parens/brackets balanced, all READMEs present.")

if __name__ == "__main__":
    main()
