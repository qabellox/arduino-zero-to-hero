"""Draw a schematic sheet that shows the actual parts, from a project netlist.

The sheet is a connection diagram in the style of a Fritzing/Tinkercad pinout, not a
table of text:

* the board is drawn as the board — PCB outline, USB connector, barrel jack, the
  ATmega DIP with its notch and pins, mounting holes, silkscreen — with the digital
  and analog/power header strips on its right edge and every connected pin carried
  out of its own pad;
* each part is drawn as the part: an LED with its triangle, cathode bar and emission
  arrows; a resistor box with its value; a SPST push button with a plunger; a pot
  with a wiper arrow; a servo with a three-wire connector; an HC-SR04 with its two
  transducers; a 16x2 LCD with a numbered header; a 74HC595 as a DIP with pin 1
  marked; and so on. Parts that have a reference designator get one (D1, R1, SW1,
  VR1, U2 ...);
* nets are coloured by function (5 V red, 3V3 orange, GND black, signals teal) and
  carry a net label, so the drawing can be read without the README.

Everything is derived from ``wiring.json`` (plus manifest metadata), so a diagram
can never drift from the documented pin map:

    python tools/render_schematics.py           # regenerate all 71 sheets
    python tools/render_schematics.py --check    # fail if a sheet is stale

Geometry is hand-computed and the output is deterministic: no SVG library, no
external asset, no font that has to be present.
"""
import html
import re

# ---------------------------------------------------------------- sheet metrics
W = 1040
MARGIN = 32
HEADER_H = 96
ROW_H = 68
TOP = 210                     # centre y of the first net row

BOARD_X = 34
BOARD_W = 212                 # PCB body
STRIP_W = 15                  # header strip along the right edge
BOARD_R = BOARD_X + BOARD_W   # right edge of the PCB body
STRIP_X = BOARD_R
PAD_X = STRIP_X + STRIP_W / 2

LABEL_R = BOARD_R - 10        # right-aligned pin label inside the PCB
WIRE_X0 = STRIP_X + STRIP_W   # wires start here
NAME_X = WIRE_X0 + 26
RES_X = 606                   # inline series resistor centre
NETLABEL_X = 430              # net label chip centre
SYM_X = 736                   # component symbols draw from here
SYM_W = 112
GND_X = SYM_X + SYM_W + 46
RETURN_X = GND_X + 12

INK = "#0f172a"
MUTED = "#526179"
LINE = "#dfe6f0"
ACCENT = "#0d6e6e"
ACCENT2 = "#1d4ed8"
DARK = "#0b172a"
PAPER = "#ffffff"
BG = "#f7f9fc"
TEAL = "#4fd1c5"
SIG = "#0d6e6e"          # signal net
PWR = "#dc2626"          # 5 V / VIN
PWR3 = "#ea580c"         # 3.3 V
GND = "#111827"          # ground
GOLD = "#d4a72c"         # header pads
PCB_TEAL = "#0f8a96"     # classic Arduino UNO teal
PCB_R4 = "#123f5a"       # UNO R4 dark blue
PCB_ESP = "#1b1b1f"      # ESP32-CAM black


def _esc(s):
    return html.escape(str(s), quote=True)


def _clip(text, limit):
    """Trim to `limit` characters with an ellipsis (SVG has no auto-wrap)."""
    text = str(text).strip()
    if len(text) <= limit:
        return text
    return text[: limit - 1].rstrip(" ,;:.-") + "…"


# ------------------------------------------------------------------ symbol map
KINDS = (
    # order matters: the first match wins, so the more specific parts come first
    # ("8x12 LED matrix" must not be drawn as a single LED).
    ("matrix", ("matrix",)),
    ("ldr", ("ldr", "photoresist", "light dependent")),
    ("rgb", ("rgb", "neopixel", "ws2812")),
    ("led", ("led", "anode", "cathode")),
    ("button", ("button", "switch", "tilt", "push")),
    ("pot", ("potentiometer", "pot ", "wiper", "knob")),
    ("buzzer", ("buzzer", "speaker", "tone")),
    ("servo", ("servo",)),
    ("lcd", ("lcd", "hd44780")),
    ("display", ("oled", "ssd1306", "display", "screen")),
    ("ultrasonic", ("hc-sr04", "ultrasonic", "trig", "echo")),
    ("sensor", ("dht", "pir", "bmp", "sensor", "temperature", "humidity", "pressure", "motion")),
    ("ic", ("74hc595", "shift register", "shift")),
    ("driver", ("uln2003", "driver", "stepper", "h-bridge", "l298", "tb6612")),
    ("motor", ("motor",)),
    ("touch", ("touch",)),
    ("joystick", ("joystick", "vrx", "vry")),
    ("power", ("5 v", "vcc", "gnd", "power", "3.3 v")),
    ("serial", ("u0r", "u0t", "ftdi", "tx", "rx", "gpio 0", "download")),
    ("i2c", ("sda", "scl", "i2c")),
    ("camera", ("camera", "ov2640", "ov3660")),
)

SHORT_BOARD = {
    "Arduino UNO (or compatible)": "ARDUINO UNO",
    "Arduino UNO R4 WiFi": "UNO R4 WIFI",
    "AI-Thinker ESP32-CAM": "ESP32-CAM",
}


def short_board(board):
    return SHORT_BOARD.get(board, str(board).upper())


def family_of(component):
    """Group the nets that belong to one physical part.

    "LCD D4" and "LCD E" are two wires of the same module, so only the first one
    gets the full symbol and the rest become labelled connector pads. An *indexed*
    part such as "Push button 2" is a separate physical button, so it keeps its
    own symbol.
    """
    parts = component.split()
    if not parts:
        return component
    if len(parts) > 1 and re.fullmatch(r"[#(]?\d+[)]?", parts[-1]):
        return component
    return parts[0].strip("():;,")


def classify(component, connection=""):
    """Best-effort component kind from the netlist's free-text description.

    The boundary is on letters only, so a part number still matches its family
    ("DHT11" -> sensor) while "enabled" does not match "led".
    """
    for text in (component.lower(), f"{component} {connection}".lower()):
        for kind, needles in KINDS:
            for n in needles:
                if re.search(r"(?<![a-z])" + re.escape(n.strip()) + r"(?![a-z])", text):
                    return kind
    return "module"


# Only "via 220 Ω" describes a resistor in series with the wire. Notes such as
# "4.7 kΩ pull-up from DATA to 5 V" are not in the signal path, so drawing a
# resistor box on the wire for them would be wrong.
SERIES_R_RE = re.compile(r"via\s+(\d+(?:\.\d+)?\s*k?)\s*Ω", re.IGNORECASE)
PULLUP_R_RE = re.compile(r"(\d+(?:\.\d+)?\s*k?)\s*Ω", re.IGNORECASE)


def resistor_value(component, connection):
    """The series resistor value in "via 220 Ω", else None."""
    m = SERIES_R_RE.search(component) or SERIES_R_RE.search(connection)
    if not m:
        return None
    return m.group(1).replace(" ", "") + "Ω"


def pullup_value(component, connection):
    """A pull-up / pull-down value mentioned in the description, e.g. "10 kΩ"."""
    m = PULLUP_R_RE.search(connection) or PULLUP_R_RE.search(component)
    return m.group(1).replace(" ", "") + "Ω" if m else None


def is_grounded(connection, component=""):
    text = f"{connection} {component}".lower()
    return bool(re.search(r"\b(gnd|ground)\b", text))


def net_colour(pin, component="", connection=""):
    """Wire colour by function: power, 3V3, ground or signal."""
    text = f"{pin} {component} {connection}".lower()
    if re.search(r"\b(gnd|ground)\b", text):
        return GND
    if re.search(r"\b(5 ?v|vin|vcc|5v)\b", text):
        return PWR
    if re.search(r"\b(3 ?v3|3\.3 ?v)\b", text):
        return PWR3
    return SIG


# ------------------------------------------------------------------ primitives
def _wire(x1, y1, x2, y2, colour=SIG, width=2.4, dash=None, cls=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    c = f' class="{cls}"' if cls else ""
    return (f'<line{c} x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{colour}" stroke-width="{width}" stroke-linecap="round"{d}/>')


def _poly(points, fill="none", stroke=INK, width=1.8, cls=""):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    c = f' class="{cls}"' if cls else ""
    return (f'<polygon{c} points="{pts}" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="{width}" stroke-linejoin="round"/>')


def _path(d, fill="none", stroke=INK, width=1.8, cap="round"):
    return (f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" '
            f'stroke-linecap="{cap}" stroke-linejoin="round"/>')


def _rect(x, y, w, h, fill=PAPER, stroke=INK, width=1.8, rx=2):
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')


def _circle(cx, cy, r, fill="none", stroke=INK, width=1.8):
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{width}"/>')


def _dot(x, y, colour=SIG, r=3.2):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{colour}"/>'


def _text(x, y, s, size=11, fill=INK, anchor="start", weight=None, family="mono"):
    w = f' font-weight="{weight}"' if weight else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" class="{family}" '
            f'font-size="{size}" fill="{fill}"{w}>{_esc(s)}</text>')


def _terminal(x, y):
    """Open terminal: a small ring where a wire meets a part."""
    return _circle(x, y, 3.0, PAPER, INK, 1.8)


def _designator(x, y, ref, value=None):
    """Reserved.

    Reference designators used to be drawn under each symbol, where they collided
    with the body of tall parts (LCD, matrix) or with the next row's text. They are
    now placed once, immediately left of the symbol on the wire, by ``build_svg``.
    """
    return ""


def _ground_symbol(x, y, colour=GND):
    """IEC earth: three shortening bars."""
    return "".join([
        _wire(x, y, x, y + 5, colour, 2.2),
        _wire(x - 13, y + 5, x + 13, y + 5, colour, 2.2),
        _wire(x - 8, y + 11, x + 8, y + 11, colour, 2.2),
        _wire(x - 4, y + 17, x + 4, y + 17, colour, 2.2),
    ])


def _resistor(x, y, value, ref=None, label_inside=False):
    """IEC resistor: a box on the wire, value beside it."""
    body_w, body_h = 56, 20
    x0, y0 = x - body_w / 2, y - body_h / 2
    if label_inside:
        label = _text(x, y + 4, value, 10.5, MUTED, "middle")
    else:
        label = _text(x, y0 - 7, value, 10.5, MUTED, "middle")
    out = [_rect(x0, y0, body_w, body_h, PAPER, INK, 2, 1.5), label]
    if ref:
        out.append(_text(x, y0 + body_h + 12, ref, 9.5, MUTED, "middle", 700))
    return "".join(out)


def _net_label(x, y, text, colour=SIG):
    """Pill carrying the net name, drawn above the wire."""
    w = max(30, 12 + len(text) * 6.2)
    return "".join([
        f'<rect x="{x - w / 2:.1f}" y="{y + 6:.1f}" width="{w:.1f}" height="16" rx="8" '
        f'fill="#ffffff" stroke="{colour}" stroke-width="1.2"/>',
        _text(x, y + 18, text, 9.5, colour, "middle", 700),
    ])


# --------------------------------------------------------------- component art
def _sym_led(x, y, colour=SIG, ref="D1", value=None):
    """LED: anode triangle, cathode bar, two emission arrows."""
    bx = x + 26
    out = [
        _wire(x + 8, y, bx, y, colour, 2.4),
        _terminal(x + 8, y),
        _poly([(bx, y - 16), (bx, y + 16), (bx + 30, y)], "none", INK, 2.2, "emit"),
        _wire(bx + 30, y - 17, bx + 30, y + 17, INK, 2.6),
        _wire(bx + 30, y, bx + 58, y, colour, 2.4),
        # emission arrows
        _path(f"M {bx + 4:.0f} {y - 20:.0f} l 12 -10", "none", INK, 1.6),
        _poly([(bx + 16, y - 30), (bx + 20, y - 26), (bx + 12, y - 26)], INK, INK, 1),
        _path(f"M {bx + 14:.0f} {y - 18:.0f} l 12 -10", "none", INK, 1.6),
        _poly([(bx + 26, y - 28), (bx + 30, y - 24), (bx + 22, y - 24)], INK, INK, 1),
        _designator(bx + 30, y + 30, ref, value),
    ]
    return "".join(out)


def _sym_rgb(x, y, colour=SIG, ref="D1", value=None):
    """RGB LED: three parallel LED arms inside one package outline."""
    out = [_wire(x + 8, y, x + 16, y, colour, 2.4), _terminal(x + 8, y)]
    out.append(_rect(x + 16, y - 26, 74, 52, "#f8fafc", INK, 1.6, 4))
    for i, c in enumerate(("#dc2626", "#16a34a", "#2563eb")):
        cx = x + 26 + i * 22
        out += [
            _poly([(cx, y - 9), (cx, y + 9), (cx + 14, y)], "none", INK, 1.5),
            _wire(cx + 14, y - 9, cx + 14, y + 9, INK, 1.6),
            _wire(cx + 5, y - 12, cx + 5, y - 18, c, 1.6),
        ]
    out.append(_wire(x + 90, y, x + 104, y, colour, 2.4))
    out.append(_designator(x + 53, y + 40, ref, value))
    return "".join(out)


def _sym_ldr(x, y, colour=SIG, ref="R2", value=None):
    """Photoresistor: resistor box with two incoming light arrows."""
    bx = x + 30
    out = [
        _wire(x + 8, y, bx, y, colour, 2.4), _terminal(x + 8, y),
        _rect(bx, y - 12, 54, 24, PAPER, INK, 1.8, 1.5),
        _wire(bx + 54, y, x + 100, y, colour, 2.4),
        _path(f"M {bx + 14:.0f} {y - 24:.0f} l 10 8", "none", INK, 1.6),
        _poly([(bx + 24, y - 16), (bx + 26, y - 11), (bx + 19, y - 13)], INK, INK, 1),
        _path(f"M {bx + 28:.0f} {y - 26:.0f} l 10 8", "none", INK, 1.6),
        _poly([(bx + 38, y - 18), (bx + 40, y - 13), (bx + 33, y - 15)], INK, INK, 1),
        _designator(bx + 27, y + 30, ref, value),
    ]
    return "".join(out)


def _sym_button(x, y, colour=SIG, ref="SW1", value=None):
    """SPST-NO push button: two contacts, a plunger and the gap between them."""
    a, b = x + 34, x + 74
    out = [
        _wire(x + 8, y, a, y, colour, 2.4), _terminal(x + 8, y),
        _circle(a, y, 3.6, PAPER, INK, 1.8), _circle(b, y, 3.6, PAPER, INK, 1.8),
        # contact bar + plunger: the interactive pages push this down when pressed
        '<g class="act">',
        _wire(a + 6, y - 12, b + 2, y - 12, INK, 2.2),          # contact bar
        _wire(a + 20, y - 22, a + 20, y - 12, INK, 2.0),        # plunger
        _wire(a + 12, y - 22, a + 28, y - 22, INK, 2.0),
        '</g>',
        _wire(b, y, x + 98, y, colour, 2.4),
        _designator(a + 20, y + 30, ref, value),
    ]
    return "".join(out)


def _sym_pot(x, y, colour=SIG, ref="VR1", value=None):
    """Potentiometer: resistor box with a wiper arrow from above."""
    bx = x + 30
    out = [
        _wire(x + 8, y, bx, y, colour, 2.4), _terminal(x + 8, y),
        _rect(bx, y - 11, 56, 22, PAPER, INK, 1.8, 1.5),
        _wire(bx + 56, y, x + 100, y, colour, 2.4),
        '<g class="act">',
        _wire(bx + 28, y - 26, bx + 28, y - 11, INK, 2.0),
        _poly([(bx + 28, y - 8), (bx + 22, y - 18), (bx + 34, y - 18)], INK, INK, 1),
        '</g>',
        _designator(bx + 28, y + 30, ref, value),
    ]
    return "".join(out)


def _sym_buzzer(x, y, colour=SIG, ref="BZ1", value=None):
    """Piezo buzzer: circle with the piezo symbol and sound waves."""
    cx, cy = x + 56, y
    return "".join([
        _wire(x + 8, y, cx - 22, y, colour, 2.4), _terminal(x + 8, y),
        _circle(cx, cy, 22, PAPER, INK, 2.0),
        _path(f"M {cx - 6:.0f} {cy - 8:.0f} l 0 16 l 12 -8 z", PAPER, INK, 1.6),
        _wire(cx + 10, cy, cx + 18, cy, INK, 1.6),
        _path(f"M {cx + 24:.0f} {cy - 12:.0f} a 14 14 0 0 1 0 24", "none", INK, 1.8),
        _path(f"M {cx + 32:.0f} {cy - 18:.0f} a 22 22 0 0 1 0 36", "none", INK, 1.8),
        _wire(cx + 22, y, x + 100, y, colour, 2.4),
        _designator(cx, y + 36, ref, value),
    ])


def _sym_servo(x, y, colour=SIG, ref="M1", value=None):
    """Hobby servo: body with a shaft, and the three-wire lead beside it."""
    bx = x + 24
    return "".join([
        _wire(x + 8, y, bx, y, colour, 2.4), _terminal(x + 8, y),
        _rect(bx, y - 20, 56, 40, PAPER, INK, 2.0, 3),
        _circle(bx + 14, y, 9, "#e2e8f0", INK, 1.6),
        _wire(bx + 14, y, bx + 14, y - 16, INK, 2.0),           # shaft
        _circle(bx + 14, y - 16, 3, PAPER, INK, 1.4),
        _text(bx + 40, y + 4, "M", 12, MUTED, "middle", 700),
        _wire(bx + 56, y, x + 104, y, colour, 2.4),
        # three-wire lead
        _path(f"M {bx + 20:.0f} {y + 20:.0f} l 0 8", "none", "#7c3f00", 2),
        _path(f"M {bx + 26:.0f} {y + 20:.0f} l 0 8", "none", PWR, 2),
        _path(f"M {bx + 32:.0f} {y + 20:.0f} l 0 8", "none", "#ea580c", 2),
        _designator(bx + 28, y + 44, ref, value),
    ])


def _sym_ultrasonic(x, y, colour=SIG, ref="U2", value="HC-SR04"):
    """HC-SR04: two transducers on a board with the crystal between them."""
    bx = x + 18
    return "".join([
        _wire(x + 8, y, bx, y, colour, 2.4), _terminal(x + 8, y),
        _rect(bx, y - 24, 88, 48, "#0f766e", "#0b3b3b", 1.8, 3),
        _circle(bx + 22, y - 2, 14, "#cbd5e1", "#0b3b3b", 1.6),
        _circle(bx + 22, y - 2, 7, "#94a3b8", "#0b3b3b", 1.2),
        _circle(bx + 62, y - 2, 14, "#cbd5e1", "#0b3b3b", 1.6),
        _circle(bx + 62, y - 2, 7, "#94a3b8", "#0b3b3b", 1.2),
        _rect(bx + 38, y + 8, 12, 8, "#e2e8f0", "#0b3b3b", 1.2, 1),
        _text(bx + 44, y + 32, "HC-SR04", 9, MUTED, "middle"),
        _wire(bx + 88, y, x + 112, y, colour, 2.4),
        _designator(bx + 44, y + 46, ref),
    ])


def _sym_sensor(x, y, colour=SIG, ref="U3", value=None):
    """Generic 3-pin sensor package (DHT11, PIR, BMP) with a grille."""
    bx = x + 22
    return "".join([
        _wire(x + 8, y, bx, y, colour, 2.4), _terminal(x + 8, y),
        _rect(bx, y - 22, 62, 44, "#e8eef7", ACCENT2, 1.8, 3),
        "".join(_wire(bx + 10, y - 12 + i * 6, bx + 52, y - 12 + i * 6, "#94a3b8", 1.6)
                for i in range(5)),
        _wire(bx + 62, y, x + 104, y, colour, 2.4),
        _designator(bx + 31, y + 40, ref, value),
    ])


def _sym_lcd(x, y, colour=SIG, ref="U4", value="16x2"):
    """HD44780 16x2 character LCD with a numbered 16-pin header."""
    bx = x + 14
    return "".join([
        _wire(x + 8, y, bx, y, colour, 2.4), _terminal(x + 8, y),
        _rect(bx, y - 28, 96, 56, "#1e7d34", "#0b3b16", 1.8, 3),        # PCB
        _rect(bx + 10, y - 20, 76, 30, "#bbe28a", "#0b3b16", 1.2, 2),   # display glass
        _text(bx + 48, y - 4, "16x2", 11, "#1c3d17", "middle", 700),
        "".join(_wire(bx + 18 + i * 6, y + 16, bx + 18 + i * 6, y + 26, GOLD, 3)
                for i in range(11)),                                   # header pins
        _wire(bx + 96, y, x + 118, y, colour, 2.4),
        _designator(bx + 48, y + 52, ref, value),
    ])


def _sym_display(x, y, colour=SIG, ref="DS1", value="OLED"):
    """SSD1306 OLED module with its four-pin I2C header."""
    bx = x + 16
    return "".join([
        _wire(x + 8, y, bx, y, colour, 2.4), _terminal(x + 8, y),
        _rect(bx, y - 26, 92, 52, "#111827", "#000000", 1.8, 3),
        _rect(bx + 8, y - 18, 76, 30, "#0b1220", "#334155", 1.2, 2),
        _text(bx + 46, y - 1, "0.96\"", 9, "#7dd3fc", "middle"),
        "".join(_wire(bx + 16 + i * 8, y + 12, bx + 16 + i * 8, y + 24, GOLD, 3)
                for i in range(4)),
        _text(bx + 46, y + 36, "GND VCC SDA SCL", 7.5, MUTED, "middle"),
        _wire(bx + 92, y, x + 112, y, colour, 2.4),
        _designator(bx + 46, y + 50, ref, value),
    ])


def _sym_ic(x, y, colour=SIG, ref="U5", value="74HC595"):
    """DIP-16 with pin 1 marked, drawn as a top view."""
    bx = x + 26
    pins = "".join([_wire(bx + 6 + i * 7, y - 18, bx + 6 + i * 7, y - 24, GOLD, 3)
                    for i in range(8)] +
                   [_wire(bx + 6 + i * 7, y + 18, bx + 6 + i * 7, y + 24, GOLD, 3)
                    for i in range(8)])
    return "".join([
        _wire(x + 8, y, bx, y, colour, 2.4), _terminal(x + 8, y),
        _rect(bx, y - 18, 62, 36, "#1f2937", "#0b1220", 1.8, 2),
        "<circle cx=\"%.1f\" cy=\"%.1f\" r=\"2.6\" fill=\"%s\"/>" % (bx + 8, y - 10, "#94a3b8"),
        _text(bx + 34, y + 4, "IC", 10, "#e2e8f0", "middle", 700),
        pins,
        _wire(bx + 62, y, x + 112, y, colour, 2.4),
        _designator(bx + 31, y + 44, ref, value),
    ])


def _sym_driver(x, y, colour=SIG, ref="U6", value="ULN2003"):
    """Darlington driver DIP with its four input pins."""
    bx = x + 24
    return "".join([
        _wire(x + 8, y, bx, y, colour, 2.4), _terminal(x + 8, y),
        _rect(bx, y - 20, 64, 40, "#1f2937", "#0b1220", 1.8, 2),
        "<circle cx=\"%.1f\" cy=\"%.1f\" r=\"2.6\" fill=\"%s\"/>" % (bx + 8, y - 12, "#94a3b8"),
        _text(bx + 34, y + 4, "DRV", 9, "#e2e8f0", "middle", 700),
        "".join(_wire(bx + 8 + i * 8, y + 20, bx + 8 + i * 8, y + 26, GOLD, 3)
                for i in range(4)),
        _wire(bx + 64, y, x + 110, y, colour, 2.4),
        _designator(bx + 32, y + 44, ref, value),
    ])


def _sym_motor(x, y, colour=SIG, ref="M1", value=None):
    """DC motor: circle with an M and the two supply terminals."""
    cx = x + 58
    return "".join([
        _wire(x + 8, y, cx - 22, y, colour, 2.4), _terminal(x + 8, y),
        _circle(cx, y, 22, PAPER, INK, 2.0),
        _text(cx, y + 5, "M", 14, INK, "middle", 700),
        _wire(cx + 22, y, cx + 40, y, colour, 2.4),
        _designator(cx, y + 38, ref, value),
    ])


def _sym_matrix(x, y, colour=SIG, ref="DS2", value="8x12"):
    """8x12 LED matrix, drawn as the grid with a few cells lit."""
    bx = x + 22
    cells = []
    lit = {(1, 2), (2, 5), (3, 3), (3, 9), (4, 6), (5, 1), (6, 8), (6, 4)}
    for r in range(8):
        for c in range(8):
            fill = TEAL if (r, c) in lit else "#0b1220"
            cells.append(f'<rect x="{bx + c * 11:.1f}" y="{y - 22 + r * 6:.1f}" width="7" '
                         f'height="4" rx="1" fill="{fill}"/>')
    return "".join([
        _wire(x + 8, y, bx, y, colour, 2.4), _terminal(x + 8, y),
        _rect(bx - 4, y - 26, 96, 52, "#111827", "#000000", 1.6, 3),
        "".join(cells),
        _wire(bx + 92, y, x + 116, y, colour, 2.4),
        _designator(bx + 44, y + 40, ref, value),
    ])


def _sym_touch(x, y, colour=SIG, ref="E1", value=None):
    """Capacitive touch pad with a finger."""
    bx = x + 28
    return "".join([
        _wire(x + 8, y, bx, y, colour, 2.4), _terminal(x + 8, y),
        _rect(bx, y - 16, 48, 32, "#fde68a", "#b45309", 1.8, 4),
        '<g class="act">',
        _path(f"M {bx + 24:.0f} {y - 24:.0f} a 9 9 0 0 1 9 9", "none", "#b45309", 1.8),
        _path(f"M {bx + 55:.0f} {y - 6:.0f} l 10 0 l 4 16 l -14 0 z", PAPER, "#b45309", 1.5),
        '</g>',
        _wire(bx + 48, y, x + 100, y, colour, 2.4),
        _designator(bx + 24, y + 32, ref, value),
    ])


def _sym_joystick(x, y, colour=SIG, ref="VR2", value="X/Y"):
    """Analog joystick: two pot tracks at right angles plus the switch."""
    bx = x + 22
    return "".join([
        _wire(x + 8, y, bx, y, colour, 2.4), _terminal(x + 8, y),
        _rect(bx, y - 22, 66, 44, "#f1f5f9", INK, 1.8, 3),
        _rect(bx + 12, y - 12, 42, 12, PAPER, INK, 1.2, 1),
        _rect(bx + 12, y + 2, 42, 12, PAPER, INK, 1.2, 1),
        '<g class="act">',
        _wire(bx + 33, y - 22, bx + 33, y - 30, INK, 2.2),
        _circle(bx + 33, y - 32, 4, "#94a3b8", INK, 1.2),
        '</g>',
        _wire(bx + 66, y, x + 104, y, colour, 2.4),
        _designator(bx + 33, y + 40, ref, value),
    ])


def _sym_camera(x, y, colour=SIG, ref="CAM1", value="OV2640"):
    """ESP32-CAM board: lens, microSD slot, antenna."""
    bx = x + 16
    return "".join([
        _wire(x + 8, y, bx, y, colour, 2.4), _terminal(x + 8, y),
        _rect(bx, y - 26, 88, 52, "#1b1b1f", "#000000", 1.8, 2),
        _circle(bx + 30, y, 15, "#0f172a", "#334155", 1.4),
        _circle(bx + 30, y, 8, "#1e293b", "#475569", 1.2),
        _path(f"M {bx + 54:.0f} {y - 16:.0f} h 26 v 32 h -26 z", "none", "#facc15", 1.4),
        _text(bx + 67, y + 4, "SD", 8, "#facc15", "middle"),
        _wire(bx + 88, y, x + 112, y, colour, 2.4),
        _designator(bx + 44, y + 44, ref, value),
    ])


def _sym_serial(x, y, colour=SIG, ref="J1", value="FTDI"):
    """6-pin FTDI/UART header."""
    bx = x + 20
    return "".join([
        _wire(x + 8, y, bx, y, colour, 2.4), _terminal(x + 8, y),
        _rect(bx, y - 16, 80, 32, "#111827", "#000000", 1.6, 2),
        "".join(_circle(bx + 12 + i * 12, y, 4.4, PAPER, GOLD, 1.6) for i in range(6)),
        _text(bx + 40, y + 30, "DTR RX TX 5V GND", 8, MUTED, "middle"),
        _wire(bx + 80, y, x + 108, y, colour, 2.4),
        _designator(bx + 40, y + 44, ref, value),
    ])


def _sym_power(x, y, colour=PWR, ref=None, value="5V"):
    """Power feed: a red rail flag with the voltage on it."""
    bx = x + 30
    return "".join([
        _wire(x + 8, y, bx, y, colour, 2.4), _terminal(x + 8, y),
        _wire(bx, y, bx, y - 14, colour, 2.4),
        _wire(bx - 16, y - 14, bx + 16, y - 14, colour, 3.0),
        _text(bx, y - 20, value, 10, colour, "middle", 700),
        _wire(bx, y, x + 74, y, colour, 2.4),
    ])


def _sym_pad(x, y, label, colour=SIG):
    """Terminal pad for the second and later nets of one multi-wire part.

    The box is sized from the label: a fixed width once clipped "SCL (I2C)" to
    "SCL (I…", which is the one thing a schematic must never do to a terminal name.
    """
    text = _clip(label, 18)
    w = max(48, min(112, 14 + len(text) * 6.1))
    return "".join([
        _wire(x + 8, y, x + 14, y, INK, 2.2),
        f'<rect x="{x + 14:.1f}" y="{y - 13:.1f}" width="{w:.0f}" height="26" rx="4" '
        f'fill="#eef4ff" stroke="{ACCENT2}" stroke-width="1.6"/>',
        _text(x + 14 + w / 2, y + 4, text, 10, ACCENT2, "middle", 700),
        _terminal(x + 8, y),
    ])


def _sym_module(x, y, colour=SIG, ref="U9", value=None):
    """Fallback: a generic but honest two-terminal module."""
    return "".join([
        _wire(x + 8, y, x + 22, y, colour, 2.4), _terminal(x + 8, y),
        _rect(x + 22, y - 18, 66, 36, PAPER, INK, 1.6, 3),
        _wire(x + 88, y, x + 108, y, colour, 2.4),
        _designator(x + 55, y + 36, ref, value),
    ])


SYMBOLS = {
    "led": _sym_led, "rgb": _sym_rgb, "ldr": _sym_ldr, "button": _sym_button,
    "pot": _sym_pot, "buzzer": _sym_buzzer, "servo": _sym_servo, "lcd": _sym_lcd,
    "display": _sym_display, "ultrasonic": _sym_ultrasonic, "sensor": _sym_sensor,
    "ic": _sym_ic, "driver": _sym_driver, "motor": _sym_motor, "matrix": _sym_matrix,
    "touch": _sym_touch, "joystick": _sym_joystick, "power": _sym_power,
    "serial": _sym_serial, "i2c": _sym_serial, "camera": _sym_camera,
    "module": _sym_module,
}

REF_PREFIX = {
    "led": "D", "rgb": "D", "ldr": "R", "button": "SW", "pot": "VR", "buzzer": "BZ",
    "servo": "M", "lcd": "U", "display": "DS", "ultrasonic": "U", "sensor": "U",
    "ic": "U", "driver": "U", "motor": "M", "matrix": "DS", "touch": "E",
    "joystick": "VR", "camera": "CAM", "serial": "J", "module": "U",
}


# --------------------------------------------------------- board pin ordering
POWER_NAMES = ("vin", "5v", "3v3", "3.3v", "gnd", "aref", "reset", "ioref")
HEADER_ORDER = {}


def pin_sort_key(pin):
    """Sort nets the way the board is laid out: digital header, analog, then power.

    Keeps the drawing readable: wires leave the header roughly in order instead of
    criss-crossing the sheet.
    """
    text = str(pin).strip().upper()
    m = re.match(r"^D?(\d{1,2})$", text)
    if m:
        return (0, int(m.group(1)), "")
    m = re.match(r"^A(\d)$", text)
    if m:
        return (1, int(m.group(1)), "")
    low = text.lower()
    if any(low.startswith(p) or p in low.split() for p in POWER_NAMES):
        return (2, 0, text)
    if "touch" in low or text.startswith("T"):
        return (3, 0, text)
    return (4, 0, text)


# ---------------------------------------------------------------- the board
def _board(colour, top, bottom, rows, board_name):
    """Draw the board with its header strip; returns (svg, pad y lookup)."""
    out = []
    pad_y = {}                      # pin string -> y

    # ---- PCB
    out.append(f'<rect x="{BOARD_X}" y="{top}" width="{BOARD_W}" '
               f'height="{bottom - top:.0f}" rx="10" fill="{colour}" stroke="#06333a" '
               f'stroke-width="2"/>')
    # mounting holes
    for hx, hy in ((BOARD_X + 16, top + 16), (BOARD_R - 16, top + 16),
                   (BOARD_X + 16, bottom - 16), (BOARD_R - 16, bottom - 16)):
        out.append(_circle(hx, hy, 5.5, "#dbe7ef", "#9fb3c8", 1.2))
        out.append(_circle(hx, hy, 2.4, "#8fa6bd", "#8fa6bd", 0.8))

    mid = (top + bottom) / 2
    tall = bottom - top

    # ---- USB connector (top) and barrel jack (bottom)
    if board_name == "ESP32-CAM":
        out.append(_rect(BOARD_X + 22, top + 26, 74, 26, "#111214", "#000", 1.4, 2))
        out.append(_text(BOARD_X + 59, top + 43, "FTDI", 8, "#94a3b8", "middle"))
    else:
        out.append(_rect(BOARD_X + 20, top + 24, 58, 34, "#c9d4dd", "#94a3b8", 1.5, 2))
        out.append(_rect(BOARD_X + 30, top + 32, 38, 18, "#8fa6bd", "#64748b", 1.2, 1))
        out.append(_text(BOARD_X + 49, top + 50, "USB", 7.5, "#334155", "middle"))
        out.append(_rect(BOARD_X + 20, bottom - 62, 46, 42, "#111214", "#000", 1.5, 3))
        out.append(_rect(BOARD_X + 30, bottom - 54, 26, 26, "#2b2f36", "#000", 1.2, 2))
        out.append(_text(BOARD_X + 43, bottom - 12, "9V", 7.5, "#e6f0f5", "middle"))

    # ---- MCU / module: centred in the space left between the connectors
    free_top, free_bottom = top + 100, bottom - 76
    if tall > 300 and free_bottom - free_top > 90:
        chip_h = min(96, free_bottom - free_top)
        chip_w = 44
        cx = BOARD_X + 74
        cy = (free_top + free_bottom) / 2
        out.append(_rect(cx - chip_w / 2, cy - chip_h / 2, chip_w, chip_h, "#1b1f24", "#000", 1.4, 2))
        out.append(f'<path d="M {cx - 8:.0f} {cy - chip_h / 2:.0f} a 8 8 0 0 1 16 0" '
                   f'fill="none" stroke="#000" stroke-width="1.6"/>')
        leg_count = max(4, int(chip_h // 14))
        for i in range(leg_count):
            ly = cy - (leg_count - 1) * 7 + i * 14
            out.append(_wire(cx - chip_w / 2 - 5, ly, cx - chip_w / 2, ly, "#cbd5e1", 2))
            out.append(_wire(cx + chip_w / 2, ly, cx + chip_w / 2 + 5, ly, "#cbd5e1", 2))
        out.append(_text(cx, cy + 4, "MCU", 8, "#cbd5e1", "middle", 700))
        # crystal below the chip
        cyx = cy + chip_h / 2 + 24
        out.append(f'<ellipse cx="{cx:.0f}" cy="{cyx:.0f}" rx="14" ry="6" fill="#cbd5e1" '
                   f'stroke="#94a3b8" stroke-width="1.2"/>')
        out.append(_text(cx, cyx + 16, "16 MHz", 7, "#e6f0f5", "middle"))

    # ---- silkscreen, kept in bands that nothing else uses
    label = {"ARDUINO UNO": "ARDUINO UNO", "UNO R4 WIFI": "UNO R4 WiFi",
             "ESP32-CAM": "ESP32-CAM"}.get(board_name, board_name)
    out.append(f'<text x="{BOARD_X + 26}" y="{top + 78}" class="mono" font-size="10" '
               f'fill="#eaf7f9" letter-spacing="1.6" font-weight="700">{_esc(label)}</text>')
    out.append(f'<text x="{BOARD_X + 26}" y="{top + 92}" class="mono" font-size="7.5" '
               f'fill="#bfe3ea" letter-spacing="1.4">ZERO TO HERO</text>')

    # ---- header strip and pads
    strip_top = rows[0][1] - 26 if rows else top + 40
    strip_bottom = rows[-1][1] + 26 if rows else bottom - 40
    out.append(f'<rect x="{STRIP_X}" y="{strip_top:.0f}" width="{STRIP_W}" '
               f'height="{strip_bottom - strip_top:.0f}" fill="#14181d" stroke="#000" '
               f'stroke-width="1"/>')
    previous_group = None
    for pin, y in rows:
        group = pin_sort_key(pin)[0]
        if previous_group is not None and group != previous_group:
            out.append(_wire(BOARD_X + 8, y - ROW_H / 2, BOARD_R - 6, y - ROW_H / 2,
                             "#bfe3ea", 1, "3 3"))
        previous_group = group
        pad_y[pin] = y
        out.append(f'<g class="pad" data-pin="{_esc(_clip(pin, 14))}">')
        out.append(f'<rect x="{STRIP_X + 2.5:.1f}" y="{y - 6:.1f}" width="{STRIP_W - 5}" '
                   f'height="12" rx="1.5" fill="{GOLD}" stroke="#8a6b12" stroke-width="0.8"/>')
        out.append(f'<text x="{LABEL_R}" y="{y + 4:.0f}" text-anchor="end" '
                   f'class="mono padlabel">{_esc(_clip(pin, 14))}</text>')
        out.append('</g>')
    return "".join(out), pad_y


# ------------------------------------------------------------------ the sheet
def build_svg(netlist):
    """Return the SVG text for one project netlist (a wiring.json dict)."""
    pins_in = list(netlist.get("pins") or [])
    title = netlist.get("project") or netlist.get("slug", "Schematic")
    slug = netlist.get("slug", "")
    board = netlist.get("board", "Arduino")
    day = netlist.get("day", "")
    difficulty = netlist.get("difficulty")
    n = len(pins_in)
    board_name = short_board(board)

    # ---- order the rows the way the board is laid out
    pins_sorted = sorted(pins_in, key=lambda p: (pin_sort_key(p.get("pin", "")),
                                                 pins_in.index(p)))
    n = len(pins_sorted)
    body_h = max(n, 1) * ROW_H
    height = HEADER_H + 92 + body_h + 176

    rows = [(p.get("pin", ""), TOP + i * ROW_H) for i, p in enumerate(pins_sorted)]

    out = []
    add = out.append
    add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {height:.0f}" '
        f'width="{W}" height="{height:.0f}" role="img" aria-labelledby="t d">')
    add(f'<title id="t">{_esc(title)} — wiring schematic</title>')
    add(f'<desc id="d">Schematic sheet: {n} net(s) between {_esc(board)} and its '
        f'components, drawn with the board, its header pads and each part as a symbol. '
        f'Generated from wiring.json; see README.md for the step-by-step hookup.</desc>')
    add('<defs><style>'
        f'text{{font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;fill:{INK}}}'
        '.mono{font-family:ui-monospace,SFMono-Regular,Menlo,monospace}'
        '.ttl{font-size:25px;font-weight:800;fill:#fff;letter-spacing:-.4px}'
        '.sub{font-size:13px;fill:#b7cae2}'
        '.kick{font-size:10.5px;letter-spacing:1.6px;fill:#6ee7d7;font-weight:700}'
        '.name{font-size:13.5px;font-weight:700;fill:' + INK + '}'
        '.conn{font-size:11.5px;fill:' + MUTED + '}'
        '.cap{font-size:10.5px;letter-spacing:1.4px;fill:' + MUTED + ';font-weight:700}'
        '.leg{font-size:11.5px;fill:' + MUTED + '}'
        '.padlabel{font-size:12px;font-weight:700;fill:#ffffff}'
        '.sans{font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}'
        '.row,.pad,.sym,.emit,.act,.net-wire{transition:stroke-width .15s ease-out}'
        '</style></defs>')

    # ---- paper + header
    add(f'<rect width="{W}" height="{height:.0f}" fill="{BG}"/>')
    add(f'<rect width="{W}" height="{HEADER_H}" fill="{DARK}"/>')
    add(f'<rect y="{HEADER_H}" width="{W}" height="4" fill="{TEAL}"/>')
    add(_text(MARGIN, 30, "WIRING SCHEMATIC · NOT TO SCALE", 10.5, "#6ee7d7", "start", 700))
    add(f'<text x="{MARGIN}" y="62" class="ttl">{_esc(_clip(title, 52))}</text>')
    meta = "  ·  ".join(x for x in [day, board, f"difficulty {difficulty}/5" if difficulty else ""] if x)
    add(f'<text x="{MARGIN}" y="84" class="sub">{_esc(_clip(meta, 78))}</text>')
    add(_text(W - MARGIN, 30, "ARDUINO ZERO TO HERO", 10.5, "#6ee7d7", "end", 700))
    add(_text(W - MARGIN, 54, slug, 11.5, "#b7cae2", "end"))
    add(_text(W - MARGIN, 74, f"{n} net{'s' if n != 1 else ''} · rev B", 11, "#8aa4c4", "end"))

    # ---- drawing frame
    frame_top = HEADER_H + 24
    add(f'<rect x="{MARGIN - 14}" y="{frame_top}" width="{W - 2 * (MARGIN - 14)}" '
        f'height="{body_h + 84:.0f}" rx="12" fill="{PAPER}" stroke="{LINE}"/>')

    if not pins_sorted:
        cy = frame_top + 84
        add(f'<rect x="{W / 2 - 220}" y="{cy - 48}" width="440" height="96" rx="10" '
            f'fill="#eef3f9" stroke="#cbd8e8"/>')
        add(_text(W / 2, cy - 10, "No external wiring", 16, INK, "middle", 700, "sans"))
        add(_text(W / 2, cy + 16, "Board on USB only — everything happens over the Serial Monitor.",
                  12.5, MUTED, "middle"))
        add(_text(W / 2, cy + 36, "see README.md for the Serial Monitor dialogue", 11, MUTED, "middle"))
        add(_text(BOARD_X + 8, frame_top + 40, "BOARD", 10.5, MUTED, "start", 700))
    else:
        board_colour = {"ARDUINO UNO": PCB_TEAL, "UNO R4 WIFI": PCB_R4,
                        "ESP32-CAM": PCB_ESP}.get(board_name, PCB_TEAL)
        board_svg, _pad_y = _board(board_colour, frame_top + 40, rows[-1][1] + 46,
                                   rows, board_name)
        add(board_svg)

        # column captions
        add(_text(BOARD_X, TOP - 92, f"BOARD · {board_name}", 10.5, MUTED, "start", 700))
        add(_text(NAME_X, TOP - 92, "PART · CONNECTION", 10.5, MUTED, "start", 700))
        add(_text(SYM_X + SYM_W / 2, TOP - 92, "SYMBOL", 10.5, MUTED, "middle", 700))
        add(_text(GND_X, TOP - 92, "RETURN", 10.5, MUTED, "middle", 700))

        counts = {}
        seen_family = set()
        add = out.append
        for i, entry in enumerate(pins_sorted):
            row_out = []
            add = row_out.append
            pin = entry.get("pin", "")
            comp = entry.get("component", "")
            conn = entry.get("connection", "")
            y = TOP + i * ROW_H
            kind = classify(comp, conn)
            fam = family_of(comp)
            first = fam not in seen_family
            seen_family.add(fam)

            colour = net_colour(pin, comp, conn)

            # reference designator
            prefix = REF_PREFIX.get(kind, "U")
            counts[prefix] = counts.get(prefix, 0) + 1
            ref = None if not first else f"{prefix}{counts[prefix]}"

            # ---- wire from the header pad to the part
            add(_wire(WIRE_X0 + 6, y, SYM_X, y, colour, 2.6, cls="net-wire"))
            add(_dot(WIRE_X0 + 6, y, colour, 3.0))

            # ---- inline series resistor
            res = resistor_value(comp, conn)
            if res and kind in ("led", "rgb", "ldr"):
                add(_resistor(RES_X, y, res, ref=None))

            # ---- reference designator (and part type), just left of the symbol
            if ref:
                add(_text(SYM_X - 12, y - 6, ref, 10.5, MUTED, "end", 700))
                kind_value = _part_value(kind, comp, conn)
                if kind_value:
                    add(_text(SYM_X - 12, y + 20, kind_value, 9.5, MUTED, "end"))

            # ---- text: part name above, connection detail below
            add(_text(NAME_X, y - 10, _clip(comp, 54), 13.5, INK, "start", 700, "sans"))
            if conn and conn.strip() not in ("—", "-"):
                add(_text(NAME_X, y + 16, _clip(conn, 54), 11.5, MUTED, "start"))

            # ---- the part
            add('<g class="sym">')
            if kind == "power":
                add(_sym_power(SYM_X, y, colour, None,
                               _clip(_power_value(pin, comp, conn), 8)))
            elif first:
                draw = SYMBOLS.get(kind, _sym_module)
                add(draw(SYM_X, y, colour, ref or "U1", None))
            else:
                signal_name = " ".join(comp.split()[len(fam.split()):]).strip(" :-—")
                add(_sym_pad(SYM_X, y, signal_name or _clip(comp, 18), colour))
            add('</g>')

            # ---- return path / open end
            if kind == "power":
                pass                       # the rail flag *is* the return
            elif is_grounded(conn, comp):
                add(_wire(SYM_X + SYM_W, y, GND_X - 12, y, GND, 2.4))
                add(_ground_symbol(GND_X, y - 12, GND))
                add(_text(GND_X + 18, y + 4, "GND", 10, GND))
            elif first:
                add(_wire(SYM_X + SYM_W, y, SYM_X + SYM_W + 16, y, colour, 2.2))
                add(_dot(SYM_X + SYM_W + 16, y, colour, 3.0))

            out.append(
                f'<g class="row" data-i="{i}" data-pin="{_esc(_clip(pin, 14))}" '
                f'data-kind="{kind}" data-fam="{_esc(fam)}" data-ref="{ref or ""}" '
                f'data-name="{_esc(_clip(comp, 60))}" data-conn="{_esc(_clip(conn, 60))}" '
                f'data-y="{y}" data-grounded="{1 if is_grounded(conn, comp) else 0}">'
                + "".join(row_out) + '</g>')
            add = out.append

    # ---- legend
    ly = frame_top + body_h + 60
    add(_wire(MARGIN, ly, W - MARGIN, ly, LINE, 1.4))
    lx = MARGIN + 6
    add(_wire(lx, ly + 34, lx + 42, ly + 34, SIG, 2.6))
    add(_text(lx + 50, ly + 38, "signal net", 11.5, MUTED))
    lx += 132
    add(_wire(lx, ly + 34, lx + 34, ly + 34, PWR, 2.6))
    add(_text(lx + 42, ly + 38, "5 V", 11.5, MUTED))
    lx += 84
    add(_wire(lx, ly + 34, lx + 34, ly + 34, GND, 2.6))
    add(_text(lx + 42, ly + 38, "GND", 11.5, MUTED))
    lx += 92
    add(_ground_symbol(lx + 12, ly + 22, GND))
    add(_text(lx + 34, ly + 38, "ground", 11.5, MUTED))
    lx += 116
    add(_resistor(lx + 30, ly + 34, "Ω", label_inside=True))
    add(_text(lx + 68, ly + 38, "series resistor", 11.5, MUTED))

    notes = [
        "Each row is one net: the board pad on the left, the part on the right, the ground return last.",
        "Pin names match the sketch and README pin table; the netlist in wiring.json is the machine-readable copy.",
        "Never power a motor, servo or LED strip from an I/O pin, and share GND with any external supply.",
    ]
    ny = ly + 66
    for line in notes:
        add(_text(MARGIN + 6, ny, line, 11.5, MUTED))
        ny += 17

    # ---- title block
    tb_w, tb_h = 330, 74
    tb_x, tb_y = W - MARGIN - tb_w, ly + 18
    add(f'<rect x="{tb_x}" y="{tb_y}" width="{tb_w}" height="{tb_h}" rx="4" fill="{PAPER}" '
        f'stroke="{LINE}"/>')
    rows_tb = [("PROJECT", slug), ("SOURCE", f"{slug}.ino · wiring.json · README.md"),
               ("SHEET", f"{n} net{'s' if n != 1 else ''} · rev B · tools/schematic.py")]
    for i, (key, value) in enumerate(rows_tb):
        ry = tb_y + 20 + i * 22
        if i:
            add(_wire(tb_x, ry - 14, tb_x + tb_w, ry - 14, LINE, 1))
        add(_text(tb_x + 12, ry, key, 8.5, MUTED, "start", 700))
        add(_text(tb_x + 92, ry, _clip(value, 36), 10, INK))

    add("</svg>")
    return "\n".join(out)


def _power_value(pin, component, connection):
    text = f"{component} {connection}".lower()
    for token, label in (("3.3", "3V3"), ("3v3", "3V3"), ("vin", "VIN"), ("5 v", "5V"),
                         ("5v", "5V"), ("gnd", "GND")):
        if token in text:
            return label
    return _clip(pin, 8)


def _part_value(kind, component, connection):
    """A short value/type string for the symbol, taken from the description."""
    text = f"{component} {connection}"
    rules = (
        ("lcd", r"(\d+\s*[x×]\s*\d+)"),
        ("display", r"(\d+\s*[x×]\s*\d+)"),
        ("sensor", r"(DHT\s?\d+|BMP\s?\d+|PIR)"),
        ("ic", r"(74HC\d+)"),
        ("driver", r"(ULN2003|L29\d|TB6612)"),
        ("servo", r"(SG90|MG9\d\d)"),
        ("buzzer", r"(active|passive)"),
    )
    for k, pattern in rules:
        if kind == k:
            m = re.search(pattern, text, re.IGNORECASE)
            if m:
                return m.group(1).replace(" ", "")
    if kind == "ldr":
        return None
    return None


def build_netlist_svg(pin_table, board, title, slug, day="", difficulty=None, **extra):
    """Convenience wrapper: a pin table [(pin, component, connection)] -> SVG."""
    netlist = {"pins": [{"pin": p, "component": c, "connection": d} for p, c, d in pin_table],
               "board": board, "project": title, "slug": slug, "day": day,
               "difficulty": difficulty}
    netlist.update(extra)
    return build_svg(netlist)
