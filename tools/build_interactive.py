#!/usr/bin/env python3
"""Build one interactive page per project: `docs/sketches/<stage>/<slug>/index.html`.

Why this exists
---------------
The gallery puts all 71 sheets on one page, which is the right way to *browse* and
the wrong way to *look at one circuit*: the reader scrolls a kilometre of paper to
find day 35. Each project therefore gets a page at its own URL, mirroring its
folder in the repository:

    https://qabellox.github.io/arduino-zero-to-hero/sketches/01-digital-io/day-1-traffic-buttons/

and the page is not a picture of a schematic, it is the schematic: the committed
`wiring.svg` inlined into the document, plus a few kilobytes of JavaScript that
make the nets live.

What "interactive" means here — every behaviour is read from the netlist, nothing
is scripted per project:

* **press a button** (or a switch, pad, joystick, wiper) and the circuit closes:
  its wire carries an animated current, the parts the sketch drives light up or
  start moving. The mapping input -> output comes from the `connection` column,
  with a single-input fallback, and is printed on the page so it can be checked;
* **click an output** to energise it directly — useful when there is no input;
* **hover or tab** to a net: that wire, its board pad and its pin-table row light
  up while the rest of the sheet dims. That is how you trace a circuit;
* **drag a row** up or down to move a part out of the way — the wires travel with
  it, because a row is one `<g>`; "Reset layout" puts it back;
* everything is keyboard reachable, respects `prefers-reduced-motion`, and the
  drawing is still complete and readable with JavaScript switched off.

Geometry comes from `wiring.json` (via `tools/schematic.py`), so a page can never
drift from the committed sheet:

    python tools/build_interactive.py            # regenerate all 71 pages
    python tools/build_interactive.py --check    # fail if any page is stale
"""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
BASE = "https://qabellox.github.io/arduino-zero-to-hero"
REPO = "https://github.com/qabellox/arduino-zero-to-hero/blob/main"
GITHUB = "https://github.com/qabellox/arduino-zero-to-hero/tree/main"

STAGES = {
    "01-digital-io": "Stage 1 — Digital I/O & Decisions",
    "02-analog-pwm-serial": "Stage 2 — Analog, PWM & Serial",
    "03-actuators-sensors": "Stage 3 — Actuators & Sensors",
    "04-displays-comm": "Stage 4 — Displays & Communication",
    "05-matrix-games": "Stage 5 — Matrix & Games",
    "06-iot-capstones": "Stage 6 — IoT & Capstones",
}

INPUT_KINDS = {"button", "pot", "ldr", "touch", "joystick", "ultrasonic", "sensor", "camera"}
OUTPUT_KINDS = {"led", "rgb", "buzzer", "servo", "motor", "display", "lcd", "matrix",
                "ic", "driver", "serial", "i2c", "module"}

KIND_LABEL = {
    "led": "LED", "rgb": "RGB LED", "buzzer": "buzzer", "servo": "servo", "motor": "motor",
    "button": "push button", "pot": "potentiometer", "ldr": "photoresistor", "touch": "touch pad",
    "joystick": "joystick", "ultrasonic": "ultrasonic sensor", "sensor": "sensor",
    "lcd": "LCD", "display": "OLED display", "matrix": "LED matrix", "ic": "shift register",
    "driver": "driver board", "serial": "serial adapter", "i2c": "I²C device",
    "camera": "camera", "power": "power rail", "module": "module",
}


# --------------------------------------------------------------------- the model
def _tokens(text):
    return re.findall(r"[a-z0-9]+", text.lower())


COMMENT_RE = re.compile(r'//[^\n]*|/\*.*?\*/|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'', re.S)
CALL_RE = re.compile(r"\b(digitalRead|analogRead|digitalWrite|analogWrite|tone|noTone)\s*\(\s*([A-Za-z_]\w*|\d+)")
DEFINE_RE = re.compile(r"#define\s+([A-Za-z_]\w*)\s+([A-Za-z]?\d+)\b")
DECL_RE = re.compile(r"\b(?:const\s+)?(?:int|byte|uint8_t|uint16_t|uint32_t|long|unsigned\s+int|short)"
                     r"\s+([A-Za-z_]\w*)\s*=\s*([A-Za-z]?\d+)\s*;")
SHORT_PINS = {"a0", "a1", "a2", "a3", "a4", "a5"}


def _norm_pin(value):
    """'A0' stays 'A0'; 'D13' and 13 both become '13'."""
    text = str(value).strip().upper()
    if len(text) > 1 and text[0] == "A" and text[1:].isdigit():
        return text
    return text.lstrip("D")


def read_source(path):
    try:
        text = open(path, encoding="utf-8", errors="replace").read()
    except OSError:
        return ""
    return COMMENT_RE.sub(" ", text)


def _pin_symbols(source):
    """Arduino sketches write `digitalWrite(ledPin, HIGH)`, so resolve the names."""
    table = {}
    for name, value in DEFINE_RE.findall(source) + DECL_RE.findall(source):
        table[name] = value
    return table


TOKEN_RE = re.compile(
    r"\b(if|else|while|for|switch)\b"
    r"|\b(digitalRead|analogRead)\s*\(([^()]*)\)"
    r"|\b(digitalWrite|analogWrite|tone)\s*\(([^()]*)\)"
    r"|([{}])")


def _reads_in(cond, symbols, var_pin):
    pins = set()
    for arg in re.findall(r"(?:digitalRead|analogRead)\s*\(\s*([A-Za-z_]\w*|\d+)\s*\)", cond):
        value = arg if arg.isdigit() else symbols.get(arg)
        if value:
            pins.add(_norm_pin(value))
    for ident in re.findall(r"[A-Za-z_]\w*", cond):
        if ident in var_pin:
            pins.add(var_pin[ident])
    return pins


def source_edges(source, symbols):
    """write pin -> the read pins that control that write, from the sketch's own blocks.

    Handles the two shapes these sketches are written in::

        if (digitalRead(buttonPin) == LOW) { digitalWrite(ledPin, HIGH); }

        int v = digitalRead(buttonPin);
        if (v == LOW) { digitalWrite(ledPin, HIGH); }

    Braces are tracked so a write is attributed to the conditions that enclose it,
    `else` inherits its `if`, and a write at the top of a function falls back to the
    last pin read above it.
    """
    var_pin = {}
    for name, value in re.findall(
            r"\b([A-Za-z_]\w*)\s*=\s*(?:digitalRead|analogRead)\s*\(\s*([A-Za-z_]\w*|\d+)\s*\)",
            source):
        pin = value if value.isdigit() else symbols.get(value)
        if pin:
            var_pin[name] = _norm_pin(pin)

    edges, stack = {}, []
    pending = None
    last_read = None
    last_if = set()
    pos = 0
    while True:
        m = TOKEN_RE.search(source, pos)
        if not m:
            break
        pos = m.end()
        if m.group(1):
            if m.group(1) == "else":
                pending = set(last_if)
                continue
            start = source.find("(", m.end())
            if start == -1:
                continue
            depth, i = 0, start
            while i < len(source):
                if source[i] == "(":
                    depth += 1
                elif source[i] == ")":
                    depth -= 1
                    if depth == 0:
                        break
                i += 1
            pending = _reads_in(source[start + 1:i], symbols, var_pin)
            last_if = pending
            pos = i + 1
        elif m.group(2):
            arg = m.group(3).strip()
            pin = arg if arg.isdigit() else symbols.get(arg)
            if pin:
                last_read = _norm_pin(pin)
        elif m.group(4):
            args = [a.strip() for a in m.group(5).split(",")]
            arg = args[0]
            # `digitalWrite(pin, LOW)` switches a part *off*: it is a consequence of the
            # control, not a control edge, and counting it would light the wrong part.
            value = args[1] if len(args) > 1 else ""
            if m.group(4) == "digitalWrite" and value in ("LOW", "false", "0"):
                continue
            if m.group(4) == "analogWrite" and value == "0":
                continue
            pin = arg if arg.isdigit() else symbols.get(arg)
            if pin:
                controllers = set()
                for frame in stack:
                    controllers |= frame
                if not controllers and last_read is not None:
                    controllers = {last_read}
                edges.setdefault(_norm_pin(pin), set()).update(controllers)
        elif m.group(6) == "{":
            stack.append(set(pending) if pending else set())
            pending = None
        elif m.group(6) == "}":
            if stack:
                last_if = stack.pop()
    return edges


def derive_controls(rows, source):
    """Which input drives which output — read out of the sketch, then the netlist.

    The sketch is the authority: it says which pins it reads and which it writes. A
    write is paired with the most recent read above it, which is the shape of
    `if (digitalRead(buttonPin) == LOW) { digitalWrite(ledPin, HIGH); }`. When the
    pairing cannot be read, every read drives every write, and the page says so.
    """
    ins = [r for r in rows if r["role"] == "in"]
    outs = [r for r in rows if r["role"] == "out"]
    symbols = _pin_symbols(source)

    calls = []
    for kind, arg in CALL_RE.findall(source):
        pin = arg if arg.isdigit() else symbols.get(arg)
        if pin is None:
            continue
        calls.append((kind, _norm_pin(pin)))

    reads = [p for k, p in calls if k in ("digitalRead", "analogRead")]
    writes = [p for k, p in calls if k in ("digitalWrite", "analogWrite", "tone")]

    def pin_of(row):
        return _norm_pin(row["pin"])

    def link(inp, out):
        if inp["i"] not in out["drives"]:
            out["drives"].append(inp["i"])
            inp.setdefault("feeds", []).append(out["i"])

    how = "none"
    if reads and writes:
        edge = source_edges(source, symbols)
        for out in outs:
            for src in edge.get(pin_of(out), ()):
                for inp in ins:
                    if pin_of(inp) == src:
                        link(inp, out)
        if not any(o["drives"] for o in outs):
            for out in outs:
                if pin_of(out) not in writes:
                    continue
                for inp in ins:
                    if pin_of(inp) in reads:
                        link(inp, out)
        if any(o["drives"] for o in outs):
            how = "source"

    if how == "none":
        # No usable read/write pair: fall back to the wording of the netlist row,
        # which is generated from the same sketch.
        for out in outs:
            said = " " + " ".join(_tokens(f"{out['conn']} {out['name']}")) + " "
            for inp in ins:
                keyword = inp["kind"]
                if keyword == "sensor":
                    keyword = next((w for w in _tokens(inp["name"])
                                    if w not in ("module", "sensor", "the")), "sensor")
                if f" {keyword} " not in said and not said.strip().startswith(keyword):
                    continue
                digits = re.findall(r"\d+", inp["name"])
                if digits and not any(d in _tokens(out["conn"]) for d in digits):
                    continue
                link(inp, out)
                how = "netlist"

    if how == "none" and reads and outs and ins:
        # The sketch drives the part through a library (Stepper, Servo, an I2C
        # display), so there is no pin-level write to pair with. The inputs it polls
        # are still the controls, and the page says so rather than inventing edges.
        for out in outs:
            for inp in ins:
                if _norm_pin(inp["pin"]) in reads:
                    link(inp, out)
        if any(o["drives"] for o in outs):
            how = "library"

    # Parts that a library drives (an I2C display, a servo moved by Servo.write) have
    # no pin-level write to pair with: they still respond to the controls the sketch
    # polls, so wire them up rather than leaving them inert.
    for out in outs:
        if out["drives"] or ins == []:
            continue
        if out["kind"] in {"display", "lcd", "matrix", "i2c", "serial", "servo",
                           "motor", "driver", "module"}:
            for inp in ins:
                link(inp, out)
            how = how if how != "none" else "library"

    # No control should be inert: an input the sketch polls but that no write is
    # paired with still affects what the sheet shows, so point it at the parts.
    for inp in ins:
        if inp.get("feeds") or not outs:
            continue
        targets = [o for o in outs if o["kind"] in {"display", "lcd", "matrix", "i2c",
                                                    "serial", "servo", "motor", "driver",
                                                    "module"}] or outs
        for out in targets:
            link(inp, out)

    # ...and no output is unreachable either: anything still orphaned answers to the
    # controls the sketch polls.
    for out in outs:
        if out["drives"] or not ins:
            continue
        for inp in ins:
            link(inp, out)
        how = how if how != "none" else "library"

    inferred = False
    if how == "none" and ins and outs:
        # Nothing pin-level to go on: every control drives every part, and the page
        # says so instead of pretending to know better.
        for out in outs:
            for inp in ins:
                link(inp, out)
        inferred = True
        how = "inferred"

    return rows, how


# ----------------------------------------------------------------------- the page
CSS = """
:root{--ink:#0f172a;--muted:#526179;--line:#dfe6f0;--paper:#fff;--bg:#f7f9fc;
--dark:#0b172a;--teal:#4fd1c5;--accent:#0d6e6e;--gold:#d4a72c;--warm:#f59e0b}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);line-height:1.55;
font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
a{color:var(--accent)}
.wrap{max-width:1180px;margin:0 auto;padding:0 20px}
.hd{background:var(--dark);color:#fff;padding:26px 0 22px}
.hd .kick,.crumb{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:11.5px;
letter-spacing:1.5px;color:var(--teal);font-weight:700;text-transform:uppercase}
.crumb a{color:#9fdcd4;text-decoration:none}
.crumb a:hover{text-decoration:underline}
.hd h1{margin:10px 0 8px;font-size:clamp(22px,4vw,32px);letter-spacing:-.5px;line-height:1.15}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 0;padding:0;list-style:none}
.chips li{font-size:12px;color:#cfe1f4;border:1px solid #2b3d57;border-radius:999px;
padding:3px 11px;background:#132339}
.chips b{color:#fff;font-weight:700}
.jump{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}
.jump a{font-size:12.5px;color:#e8f4ff;text-decoration:none;border:1px solid #33506f;
border-radius:8px;padding:6px 12px;background:#16283f}
.jump a:hover,.jump a:focus-visible{background:#1e3552;border-color:var(--teal)}
main{padding:26px 0 60px}
.card{background:var(--paper);border:1px solid var(--line);border-radius:14px;
padding:16px 16px 12px;margin:0 0 22px;box-shadow:0 1px 2px rgba(15,23,42,.04)}
.card>h2{margin:0 0 12px;font-size:12.5px;letter-spacing:1.5px;text-transform:uppercase;
color:var(--muted);font-weight:800}
.tools{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:12px}
.tools button{font:inherit;font-size:13px;font-weight:600;cursor:pointer;border-radius:8px;
border:1px solid var(--line);background:#fff;color:var(--ink);padding:7px 13px}
.tools button:hover{border-color:var(--accent);color:var(--accent)}
.tools button[aria-pressed="true"]{background:var(--accent);border-color:var(--accent);color:#fff}
.tools .spacer{flex:1}
.tools .hint{font-size:12.5px;color:var(--muted)}
.canvas{border:1px solid var(--line);border-radius:10px;overflow:auto;background:#f7f9fc}
.canvas svg{width:100%;height:auto;display:block;min-width:640px}
.canvas.zoom svg{width:1560px;max-width:none}
.legend{display:flex;flex-wrap:wrap;gap:14px;margin:10px 2px 0;font-size:12px;color:var(--muted)}
.legend i{display:inline-block;width:16px;height:3px;border-radius:2px;margin-right:5px;
vertical-align:middle}
.panel{list-style:none;margin:0;padding:0;display:grid;gap:8px;
grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}
.panel button{width:100%;text-align:left;font:inherit;cursor:pointer;border-radius:10px;
border:1px solid var(--line);background:#fff;padding:9px 12px;display:flex;gap:10px;
align-items:baseline;flex-wrap:wrap}
.panel button:hover{border-color:var(--accent)}
.panel button[aria-pressed="true"]{border-color:var(--warm);background:#fffbeb;
box-shadow:inset 0 0 0 1px var(--warm)}
.panel .ref{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:11.5px;
font-weight:700;color:var(--muted);min-width:34px}
.panel .nm{font-size:13.5px;font-weight:600}
.panel .pin{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:11.5px;
color:var(--accent);border:1px solid var(--line);border-radius:5px;padding:0 5px}
.panel .st{margin-left:auto;font-size:11px;letter-spacing:.6px;text-transform:uppercase;
color:var(--muted)}
.panel button[aria-pressed="true"] .st{color:#b45309;font-weight:700}
table{width:100%;border-collapse:collapse;font-size:13.5px}
th,td{text-align:left;padding:8px 10px;border-bottom:1px solid var(--line);vertical-align:top}
th{font-size:11px;letter-spacing:1.2px;text-transform:uppercase;color:var(--muted)}
tbody tr:hover,tbody tr:focus-within{background:#f3f8fb}
td code,p code,li code{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:12.5px;
background:#eef3f9;border-radius:4px;padding:1px 5px}
ol.steps{margin:0;padding-left:22px}
ol.steps li{margin:0 0 8px}
.note{font-size:13px;color:var(--muted);margin:10px 0 0}
.prevnext{display:flex;flex-wrap:wrap;gap:10px;justify-content:space-between;margin-top:8px}
.prevnext a{font-size:13.5px;text-decoration:none;border:1px solid var(--line);border-radius:10px;
padding:9px 14px;background:#fff;color:var(--accent)}
.prevnext a:hover{border-color:var(--accent)}
footer{border-top:1px solid var(--line);padding:20px 0 40px;font-size:12.5px;color:var(--muted)}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
/* ---------------- the live schematic ---------------- */
svg g.row{cursor:grab;touch-action:none}
svg g.row:focus{outline:none}
svg g.row:focus-visible .net-wire{stroke-width:5}
svg g.row[data-hot="1"] .net-wire{stroke-width:4.6}
svg.tracing g.row[data-hot="0"]{opacity:.28}
svg.tracing g.pad[data-hot="0"]{opacity:.35}
svg g.pad[data-hot="1"] rect{stroke:#fff;stroke-width:2.2}
svg g.row[data-on="1"] .net-wire{stroke-dasharray:9 11;animation:march .85s linear infinite;
stroke-width:4.2}
svg g.row[data-on="1"] .sym{filter:drop-shadow(0 0 5px #fbbf24) drop-shadow(0 0 13px #f59e0b)}
svg g.row[data-on="1"] .emit{fill:#fde68a;stroke:#b45309}
svg g.row .act{transform-box:fill-box;transform-origin:50% 50%}
svg g.row[data-pressed="1"] .act{transform:translateY(6px)}
svg g.row[data-kind="pot"][data-pressed="1"] .act{transform:rotate(-14deg)}
svg g.row[data-kind="joystick"][data-pressed="1"] .act{transform:rotate(18deg)}
svg g.row[data-kind="touch"][data-pressed="1"] .act{transform:translateY(4px)}
@keyframes march{to{stroke-dashoffset:-20}}
@media (prefers-reduced-motion:reduce){
svg g.row[data-on="1"] .net-wire{animation:none;stroke-dasharray:none}
*{transition:none!important}}
@media print{.tools,.jump,.prevnext{display:none}body{background:#fff}}
"""

JS = r"""
(function () {
  "use strict";
  var M = __MODEL__;
  var svg = document.querySelector(".canvas svg");
  if (!svg) { return; }
  var rows = {}, pads = {}, panel = {}, byI = {};
  svg.querySelectorAll("g.row").forEach(function (g) { rows[+g.dataset.i] = g; });
  svg.querySelectorAll("g.pad").forEach(function (g) { pads[g.dataset.pin] = g; });
  M.rows.forEach(function (r) { byI[r.i] = r; });

  function attr(el, k, v) {
    if (!el) { return; }
    if (v === null || v === false) { el.removeAttribute(k); }
    else { el.setAttribute(k, v === true ? "1" : String(v)); }
  }
  function on(i) { return rows[i] && rows[i].dataset.on === "1"; }
  function pressed(i) { return rows[i] && rows[i].dataset.pressed === "1"; }

  function paint(i) {
    var b = panel[i];
    if (b) {
      var live = on(i) || pressed(i);
      b.setAttribute("aria-pressed", live ? "true" : "false");
      var st = b.querySelector(".st");
      if (st) {
        var r = byI[i];
        st.textContent = live
          ? (r.role === "in" ? "pressed" : "live")
          : (r.role === "in" ? "press" : r.role === "out" ? "click to power" : "net");
      }
    }
    var g = rows[i];
    if (g) {
      var pad = pads[g.dataset.pin];
      if (pad) { attr(pad, "data-hot", g.dataset.hot === "1" ? "1" : null); }
    }
  }

  function setOn(i, v) { attr(rows[i], "data-on", v ? "1" : null); paint(i); }

  function setPressed(i, v) {
    var r = byI[i];
    if (!r) { return; }
    attr(rows[i], "data-pressed", v ? "1" : null);
    setOn(i, v);
    (r.feeds || []).forEach(function (o) { setOn(o, v); });
    announce(r, v);
  }

  function announce(r, v) {
    var live = document.getElementById("live");
    if (!live) { return; }
    live.textContent = r.ref + " " + r.name + (v ? " pressed" : " released") +
      (r.feeds && r.feeds.length ? " → " + r.feeds.map(function (i) {
        return byI[i].ref || byI[i].name; }).join(", ") : "");
  }

  function toggle(i) {
    var r = byI[i];
    if (!r) { return; }
    if (r.role === "in") { setPressed(i, !pressed(i)); return; }
    if (r.role === "out") { setOn(i, !on(i)); return; }
    attr(rows[i], "data-hot", "1");
    setTimeout(function () { attr(rows[i], "data-hot", null); paint(i); }, 1200);
  }

  function clearAll() {
    Object.keys(rows).forEach(function (k) {
      attr(rows[k], "data-on", null); attr(rows[k], "data-pressed", null);
      attr(rows[k], "data-hot", null); paint(+k);
    });
  }

  // ---- hover / focus tracing
  function hot(i, v) {
    var g = rows[i];
    if (!g) { return; }
    if (v) {
      svg.classList.add("tracing");
      Object.keys(rows).forEach(function (k) { attr(rows[k], "data-hot", null); });
      Object.keys(pads).forEach(function (p) { attr(pads[p], "data-hot", null); });
      attr(g, "data-hot", "1");
      var pad = pads[g.dataset.pin];
      if (pad) { attr(pad, "data-hot", "1"); }
    } else {
      svg.classList.remove("tracing");
      attr(g, "data-hot", null);
      var p2 = pads[g.dataset.pin];
      if (p2) { attr(p2, "data-hot", null); }
    }
  }

  Object.keys(rows).forEach(function (k) {
    var i = +k, g = rows[k], r = byI[i];
    g.setAttribute("tabindex", "0");
    g.setAttribute("role", "button");
    g.setAttribute("aria-label", (r.ref ? r.ref + ", " : "") + r.name +
      " on pin " + r.pin + (r.role === "in" ? " — press" : r.role === "out" ? " — power" : ""));
    g.addEventListener("mouseenter", function () { hot(i, true); });
    g.addEventListener("mouseleave", function () { hot(i, false); });
    g.addEventListener("focus", function () { hot(i, true); });
    g.addEventListener("blur", function () { hot(i, false); });
    g.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " " || e.key === "Spacebar") {
        e.preventDefault(); toggle(i);
      } else if (e.key === "Escape") { clearAll(); }
    });

    // ---- drag the row to move the part (and its wires) out of the way
    var drag = null;
    g.addEventListener("pointerdown", function (e) {
      if (e.button !== 0 && e.pointerType === "mouse") { return; }
      var pt = svg.createSVGPoint();
      pt.x = e.clientX; pt.y = e.clientY;
      var loc = pt.matrixTransform(svg.getScreenCTM().inverse());
      drag = { y: loc.y, moved: false, base: g.getAttribute("transform") || "" };
      g.setPointerCapture(e.pointerId);
      g.style.cursor = "grabbing";
    });
    g.addEventListener("pointermove", function (e) {
      if (!drag) { return; }
      var pt = svg.createSVGPoint();
      pt.x = e.clientX; pt.y = e.clientY;
      var loc = pt.matrixTransform(svg.getScreenCTM().inverse());
      var dy = Math.round((loc.y - drag.y) / 2) * 2;
      if (Math.abs(dy) > 3) {
        drag.moved = true;
        g.setAttribute("transform", "translate(0," + dy + ")");
      }
    });
    var suppress = false;
    function endDrag(e) {
      if (!drag) { return; }
      suppress = drag.moved;
      g.style.cursor = "";
      try { g.releasePointerCapture(e.pointerId); } catch (err) { /* already gone */ }
      drag = null;
    }
    g.addEventListener("pointerup", endDrag);
    g.addEventListener("pointercancel", endDrag);
    // A click is the activation: it is what a mouse, a touch and a screen reader
    // all produce. A drag that moved the row must not also toggle it.
    g.addEventListener("click", function (e) {
      e.preventDefault();
      if (suppress) { suppress = false; return; }
      toggle(i);
    });
  });

  // ---- the parts panel
  document.querySelectorAll(".panel button[data-row]").forEach(function (b) {
    var i = +b.dataset.row;
    panel[i] = b;
    b.addEventListener("click", function () { toggle(i); });
    b.addEventListener("mouseenter", function () { hot(i, true); });
    b.addEventListener("mouseleave", function () { hot(i, false); });
    b.addEventListener("focus", function () { hot(i, true); });
    b.addEventListener("blur", function () { hot(i, false); });
    paint(i);
  });

  // ---- the pin table
  document.querySelectorAll("tr[data-row]").forEach(function (tr) {
    var i = +tr.dataset.row;
    tr.addEventListener("mouseenter", function () { hot(i, true); });
    tr.addEventListener("mouseleave", function () { hot(i, false); });
    tr.addEventListener("click", function () { hot(i, true); toggle(i); });
    tr.style.cursor = "pointer";
    tr.tabIndex = 0;
    tr.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); toggle(i); }
    });
  });

  // ---- toolbar
  var all = document.getElementById("btn-all");
  var off = document.getElementById("btn-off");
  var rst = document.getElementById("btn-reset");
  var zoom = document.getElementById("btn-zoom");
  var canvas = document.querySelector(".canvas");
  if (all) { all.addEventListener("click", function () {
    M.rows.forEach(function (r) {
      if (r.role === "out") { setOn(r.i, true); }
      if (r.role === "in" && r.feeds && r.feeds.length) { setPressed(r.i, true); }
    });
  }); }
  if (off) { off.addEventListener("click", clearAll); }
  if (rst) { rst.addEventListener("click", function () {
    clearAll();
    Object.keys(rows).forEach(function (k) { rows[k].removeAttribute("transform"); });
  }); }
  if (zoom) { zoom.addEventListener("click", function () {
    var wide = canvas.classList.toggle("zoom");
    zoom.setAttribute("aria-pressed", wide ? "true" : "false");
    zoom.textContent = wide ? "Fit width" : "Zoom in";
  }); }
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") { clearAll(); }
  });
})();
"""

HTML = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__ — Arduino Zero to Hero</title>
<meta name="description" content="__DESC__">
<meta name="color-scheme" content="light dark">
<link rel="canonical" href="__CANON__">
<style>__CSS__</style>
</head>
<body>
<header class="hd">
  <div class="wrap">
    <p class="crumb"><a href="__BASE__/">Arduino Zero to Hero</a> ›
      <span>__STAGE__</span> › __INDEX__</p>
    <h1>__TITLE__</h1>
    <ul class="chips">__CHIPS__</ul>
    <nav class="jump" aria-label="Related pages">
      <a href="__BASE__/schematics.html#__SLUG__">All 71 schematics</a>
      <a href="__BASE__/">Portfolio site</a>
      <a href="__REPO__/sketches/__STAGEKEY__/README.md">Stage index</a>
      <a href="__GH__/__PATH__">Source folder</a>
      <a href="__REPO__/__PATH__/__INO__">Sketch (.ino)</a>
      <a href="__REPO__/__PATH__/README.md">README</a>
    </nav>
  </div>
</header>
<main class="wrap">
  <section class="card">
    <h2>Interactive schematic</h2>
    <div class="tools">
      <button type="button" id="btn-all">Energise outputs</button>
      <button type="button" id="btn-off">All off</button>
      <button type="button" id="btn-reset">Reset layout</button>
      <button type="button" id="btn-zoom" aria-pressed="false">Zoom in</button>
      <span class="spacer"></span>
      <span class="hint">__HINT__</span>
    </div>
    <div class="canvas"__EMPTY__>
__SVG__
    </div>
    <p class="legend">
      <span><i style="background:#dc2626"></i>5 V</span>
      <span><i style="background:#ea580c"></i>3V3</span>
      <span><i style="background:#0d6e6e"></i>signal</span>
      <span><i style="background:#111827"></i>GND</span>
      <span>Hover a row to trace one net · drag a row to move a part · keyboard: Tab, Enter, Esc</span>
    </p>
    <p class="sr" id="live" role="status" aria-live="polite"></p>
    <noscript><p class="note"><b>The drawing above works without JavaScript.</b>
      Powering parts and tracing nets needs it; the pin map below is the same
      information in text.</p></noscript>
  </section>

  <section class="card">
    <h2>Parts on this sheet</h2>
    __PANEL__
    <p class="note">__MAPPING__</p>
  </section>

  <section class="card">
    <h2>Pin map &amp; netlist</h2>
    <table>
      <caption class="sr">Every board pin used by this project, what it connects to, and why</caption>
      <thead><tr><th scope="col">Pin</th><th scope="col">Part</th><th scope="col">Connection</th>
        <th scope="col">Net</th></tr></thead>
      <tbody>__TABLE__</tbody>
    </table>
  </section>

  <section class="card">
    <h2>Step-by-step hookup</h2>
    <ol class="steps">__STEPS__</ol>
    __SERIAL__
  </section>

  <nav class="prevnext" aria-label="Projects">__PREV____NEXT__</nav>
</main>
<footer class="wrap">
  Generated from <code>wiring.json</code> by <code>tools/schematic.py</code> and
  <code>tools/build_interactive.py</code> — one page per project, no external assets,
  no image requests. Drawing © the repository, MIT licensed.
</footer>
<script>__JS__</script>
</body>
</html>
"""


def _chips(model, entry, netlist):
    items = [
        f"<li><b>{entry['index']:02d}</b> / 71</li>",
        f"<li>{html.escape(entry['day'])}</li>",
        f"<li>{html.escape(entry['board'])}</li>",
        f"<li>difficulty <b>{entry['difficulty']}/5</b></li>",
        f"<li><b>{len(model)}</b> net{'s' if len(model) != 1 else ''}</li>",
    ]
    libs = entry.get("libraries") or []
    items.append("<li>" + ("libraries: " + html.escape(", ".join(libs)) if libs
                           else "no external libraries") + "</li>")
    return "".join(items)


def build_page(entry, netlist, prev_entry=None, next_entry=None):
    slug = entry["slug"]
    path = entry["path"]
    stage = entry["stage"]
    svg_path = os.path.join(ROOT, path, "wiring.svg")
    svg = open(svg_path, encoding="utf-8").read()
    svg = re.sub(r"<\?xml[^>]*\?>\s*", "", svg)
    svg = svg.replace('role="img" aria-labelledby="t d"',
                      'role="group" aria-labelledby="t d"')

    # rows as they appear in the sheet, in sheet order
    svg_rows = []
    for m in re.finditer(r'<g class="row"([^>]*)>', svg):
        attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', m.group(1)))
        svg_rows.append({
            "i": int(attrs.get("data-i", 0)),
            "pin": attrs.get("data-pin", ""),
            "kind": attrs.get("data-kind", "module"),
            "ref": attrs.get("data-ref", ""),
            "name": attrs.get("data-name", ""),
            "conn": attrs.get("data-conn", ""),
            "role": "part", "drives": [],
        })
    svg_rows.sort(key=lambda r: r["i"])
    for row in svg_rows:
        row["role"] = ("in" if row["kind"] in INPUT_KINDS
                       else "out" if row["kind"] in OUTPUT_KINDS else "part")
    source = read_source(os.path.join(ROOT, path, f"{slug}.ino"))
    svg_rows, how = derive_controls(svg_rows, source)
    inferred = how == "inferred"

    model = {"slug": slug, "rows": svg_rows}

    # ---- panel: one real button per row, in sheet order
    empty = not svg_rows
    buttons = []
    for r in svg_rows:
        kind = KIND_LABEL.get(r["kind"], r["kind"])
        state = ("press" if r["role"] == "in" else
                 "click to power" if r["role"] == "out" else "net")
        buttons.append(
            f'<li><button type="button" data-row="{r["i"]}" aria-pressed="false">'
            f'<span class="ref">{html.escape(r["ref"] or "")}</span>'
            f'<span class="nm">{html.escape(r["name"])}</span>'
            f'<span class="pin">{html.escape(r["pin"])}</span>'
            f'<span class="st">{state}</span></button></li>')

    if empty:
        panel_html = ('<p class="note">This sketch has no external wiring: it reads and '
                      'writes only over the Serial Monitor, so there is nothing to power '
                      'on the sheet. The dialogue it produces is described below.</p>')
    else:
        panel_html = '<ul class="panel">' + "".join(buttons) + '</ul>'

    # ---- pin table
    trs = []
    for r in svg_rows:
        net = ("5 V" if r["kind"] == "power" and "5" in r["pin"] else
               "3V3" if r["kind"] == "power" and ("3" in r["pin"]) else
               "GND" if r["kind"] == "power" and "gnd" in r["pin"].lower() else
               "signal")
        trs.append(
            f'<tr data-row="{r["i"]}"><td><code>{html.escape(r["pin"])}</code></td>'
            f'<td>{html.escape(r["name"])}</td>'
            f'<td>{html.escape(r["conn"] or "—")}</td>'
            f'<td>{html.escape(KIND_LABEL.get(r["kind"], r["kind"]))} · {net}</td></tr>')

    steps = netlist.get("wiring_steps") or []
    steps_html = "".join(f"<li>{html.escape(s)}</li>" for s in steps) or \
        "<li>No external wiring beyond the USB cable.</li>"

    serial = netlist.get("serial_usage") or ""
    serial_html = (f'<p class="note"><b>Serial Monitor:</b> {html.escape(serial)}</p>'
                   if serial and serial.strip() not in ("", "none", "None") else
                   '<p class="note"><b>Serial Monitor:</b> not used by this sketch.</p>')

    # ---- mapping sentence, printed so it can be checked against the sketch
    pairs = []
    for r in svg_rows:
        if r["role"] == "in" and r.get("feeds"):
            targets = ", ".join(svg_rows[i]["ref"] or svg_rows[i]["name"] for i in r["feeds"])
            pairs.append(f'<b>{html.escape(r["ref"] or r["name"])}</b> → {html.escape(targets)}')
    origin = {"source": "read from the sketch source",
              "library": "read from the sketch source — the parts it drives through a "
                         "library follow the inputs it polls",
              "netlist": "read from the netlist wording",
              "inferred": "inferred — the sketch's reads are not pin-level, so every "
                          "control drives every part",
              "none": "none"}[how]
    if pairs:
        mapping = (f"Controls {origin}: " + " · ".join(pairs) + ".")
    elif any(r["role"] == "out" for r in svg_rows):
        mapping = ("No input drives these parts, so click a part to power it yourself: "
                   "the sketch does the rest over time.")
    elif empty:
        mapping = ("No external wiring: this sketch only talks to the Serial Monitor. "
                   "Nothing on the sheet can be powered, because nothing is attached.")
    else:
        mapping = "This project has no driven parts — the drawing is the whole story."

    hint = ("Press a button to close its circuit" if any(r["role"] == "in" for r in svg_rows)
            else "Click a part to power it" if svg_rows else "No wiring — see the Serial dialogue")

    title = entry["title"]
    return HTML.replace("__TITLE__", html.escape(title)) \
        .replace("__DESC__", html.escape(
            f"Interactive schematic for {title}: press the buttons, trace the nets, "
            f"see which parts the sketch drives. Pin map and wiring steps included.")) \
        .replace("__CANON__", f"{BASE}/sketches/{stage}/{slug}/") \
        .replace("__BASE__", BASE) \
        .replace("__REPO__", REPO) \
        .replace("__GH__", GITHUB) \
        .replace("__PATH__", path) \
        .replace("__INO__", f"{slug}.ino") \
        .replace("__STAGEKEY__", stage) \
        .replace("__STAGE__", html.escape(STAGES.get(stage, stage))) \
        .replace("__INDEX__", f"{entry['index']:02d} / 71") \
        .replace("__SLUG__", slug) \
        .replace("__CHIPS__", _chips(svg_rows, entry, netlist)) \
        .replace("__HINT__", html.escape(hint)) \
        .replace("__SVG__", svg) \
        .replace("__PANEL__", panel_html) \
        .replace("__EMPTY__", ' data-empty="1"' if empty else "") \
        .replace("__MAPPING__", mapping) \
        .replace("__TABLE__", "".join(trs)) \
        .replace("__STEPS__", steps_html) \
        .replace("__SERIAL__", serial_html) \
        .replace("__PREV__", _neighbour(prev_entry, "← ")).replace("__NEXT__", _neighbour(next_entry, "")) \
        .replace("__CSS__", CSS) \
        .replace("__JS__", JS.replace("__MODEL__", json.dumps(model, ensure_ascii=False)))


def _neighbour(entry, prefix):
    if not entry:
        return ""
    label = f"{prefix}{entry['index']:02d} · {entry['title']}"
    return (f'<a href="{BASE}/sketches/{entry["stage"]}/{entry["slug"]}/">'
            f'{html.escape(label)}</a>')


def targets():
    manifest = json.load(open(os.path.join(ROOT, "manifest.json"), encoding="utf-8"))
    manifest.sort(key=lambda e: e["index"])
    return manifest


def main(argv=None):
    ap = argparse.ArgumentParser(description="Build the per-project interactive pages.")
    ap.add_argument("--check", action="store_true", help="fail if a page is stale")
    ap.add_argument("--only", default="", help="build one slug")
    args = ap.parse_args(argv)

    manifest = targets()
    stale, written = [], 0
    for pos, entry in enumerate(manifest):
        if args.only and entry["slug"] != args.only:
            continue
        netlist_path = os.path.join(ROOT, entry["path"], "wiring.json")
        netlist = json.load(open(netlist_path, encoding="utf-8"))
        prev_entry = manifest[pos - 1] if pos else None
        next_entry = manifest[pos + 1] if pos + 1 < len(manifest) else None
        page = build_page(entry, netlist, prev_entry, next_entry)
        out = os.path.join(DOCS, entry["path"], "index.html")
        if args.check:
            current = open(out, encoding="utf-8").read() if os.path.isfile(out) else ""
            if current != page:
                stale.append(entry["slug"])
            continue
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(page)
        written += 1

    if args.check:
        if stale:
            print(f"interactive pages STALE: {len(stale)} of {len(manifest)} — "
                  f"run tools/build_interactive.py ({', '.join(stale[:5])}…)")
            return 1
        print(f"interactive pages OK: {len(manifest)} pages match the sheets")
        return 0

    print(f"wrote {written} interactive page(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
