"""Draw a publication-quality SVG schematic sheet from a project netlist.

The sheet is a real schematic-style drawing (board outline, pin stubs, wires,
inline resistors, IEC-ish component symbols and ground symbols) instead of the
pin/net table used by earlier revisions of the repository.

Everything is derived from ``wiring.json`` (and the manifest metadata), so a
diagram can never drift from the pin map documented in the sketch README:

    python tools/render_schematics.py          # regenerate every project
    python tools/render_schematics.py --check   # fail if a sheet is stale

The drawing is deliberately dependency-free: hand-computed geometry, no
external SVG library, deterministic output.
"""
import html
import math
import re

# ---------------------------------------------------------------- sheet metrics
W = 1040
MARGIN = 32
HEADER_H = 104
ROW_H = 66
TOP = 196                 # centre y of the first net row
BOARD_X = 46
BOARD_W = 176
PIN_TAG_W = 58
WIRE_START = BOARD_X + BOARD_W - 6
NAME_X = WIRE_START + 30
SYM_X = 748
SYM_W = 104
SYM_H = 52
GND_X = SYM_X + SYM_W + 44
FOOTER_H = 176

INK = "#0f172a"
MUTED = "#526179"
LINE = "#dfe6f0"
ACCENT = "#0d6e6e"
ACCENT2 = "#1d4ed8"
DARK = "#0b172a"
PAPER = "#ffffff"
BG = "#f7f9fc"
TEAL = "#4fd1c5"
SIG = "#0d6e6e"       # signal net
GND = "#111827"       # ground reference


def _esc(s):
    return html.escape(str(s), quote=True)


def _clip(text, limit):
    """Trim to `limit` characters with an ellipsis (SVG has no auto-wrap)."""
    text = str(text).strip()
    if len(text) <= limit:
        return text
    return text[: limit - 1].rstrip(" ,;:.") + "…"


def _wrap(text, width):
    words, lines, cur = str(text).split(), [], ""
    for w in words:
        if not cur:
            cur = w
        elif len(cur) + 1 + len(w) <= width:
            cur += " " + w
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# ------------------------------------------------------------------ symbol map
KINDS = (
    # order matters: the first match wins, so the more specific parts come first
    # ("8×12 LED matrix" must not be drawn as a single LED).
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

    Matching is done on whole words: a plain substring test drew LEDs for buttons
    whose note reads "internal pull-up enabled", because "enabled" contains "led".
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


def resistor_value(component, connection):
    m = SERIES_R_RE.search(f"{component} {connection}")
    if not m:
        return None
    return m.group(1).replace(" ", "") + "Ω"


def is_grounded(connection, component):
    text = f"{connection} {component}".lower()
    return ("gnd" in text) or ("ground" in text) or ("cathode to gnd" in text)


# ------------------------------------------------------------------- primitives
def _wire(x1, y1, x2, y2, colour=SIG, width=2.4, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{colour}" stroke-width="{width}" stroke-linecap="round"{d}/>')


def _dot(x, y, colour=SIG, r=3.4):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{colour}"/>'


def _ground_symbol(x, y):
    """Standard earth symbol: three shrinking bars."""
    return "".join([
        _wire(x, y, x, y + 10, GND, 2.2),
        _wire(x - 11, y + 10, x + 11, y + 10, GND, 2.2),
        _wire(x - 7, y + 15, x + 7, y + 15, GND, 2.2),
        _wire(x - 3.4, y + 20, x + 3.4, y + 20, GND, 2.2),
    ])


def _resistor(x, y, label, label_inside=False):
    """IEC-style boxed resistor centred on the wire, with a value label.

    In a net row the label sits above the body; in the legend there is no row above
    it, so it goes inside, where it cannot be mistaken for a stray glyph.
    """
    body_w, body_h = 54, 18
    x0 = x - body_w / 2
    y0 = y - body_h / 2
    if label_inside:
        text = (f'<text x="{x:.1f}" y="{y + 4:.1f}" text-anchor="middle" class="mono" '
                f'font-size="11" fill="{MUTED}">{_esc(label)}</text>')
    else:
        text = (f'<text x="{x:.1f}" y="{y0 - 7:.1f}" text-anchor="middle" class="mono" '
                f'font-size="11" fill="{MUTED}">{_esc(label)}</text>')
    return "".join([
        f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{body_w}" height="{body_h}" rx="2" '
        f'fill="{PAPER}" stroke="{INK}" stroke-width="2"/>',
        text,
    ])


def _terminal(x, y):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>'


# --------------------------------------------------------------------- symbols
def _sym_led(x, y):
    """LED: triangle + cathode bar + emission arrows, anode on the left."""
    lx = x + 16
    return "".join([
        f'<path d="M{lx} {y - 15} L{lx + 30} {y} L{lx} {y + 15} Z" fill="{TEAL}" stroke="{INK}" stroke-width="2"/>',
        _wire(lx + 30, y - 17, lx + 30, y + 17, INK, 2.6),
        _wire(lx + 40, y - 13, lx + 52, y - 21, ACCENT, 1.8),
        f'<path d="M{lx + 52} {y - 21} l-6 1 l3 5 z" fill="{ACCENT}"/>',
        _wire(lx + 40, y - 2, lx + 52, y - 10, ACCENT, 1.8),
        f'<path d="M{lx + 52} {y - 10} l-6 1 l3 5 z" fill="{ACCENT}"/>',
        _terminal(x + 8, y), _terminal(x + 96, y),
        _wire(x + 8, y, lx, y, INK, 2), _wire(lx + 30, y, x + 96, y, INK, 2),
    ])


def _sym_rgb(x, y):
    """RGB LED: three anodes into one common cathode."""
    lx = x + 22
    parts = [f'<rect x="{lx}" y="{y - 16}" width="34" height="32" rx="5" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>',
             f'<circle cx="{lx + 11}" cy="{y}" r="4.6" fill="#dc2626"/>',
             f'<circle cx="{lx + 17}" cy="{y}" r="4.6" fill="#16a34a"/>',
             f'<circle cx="{lx + 23.5}" cy="{y}" r="4.6" fill="#2563eb"/>']
    parts += [_terminal(x + 8, y), _terminal(x + 96, y)]
    return "".join(parts)


def _sym_ldr(x, y):
    """Photoresistor: resistor body with incoming light arrows."""
    body = (f'<rect x="{x + 26:.1f}" y="{y - 14}" width="46" height="28" rx="4" fill="{PAPER}" '
            f'stroke="{INK}" stroke-width="2"/>')
    zig = f'<path d="M{x + 32} {y} l6 -9 l8 18 l8 -18 l8 18 l8 -18 l6 9" fill="none" stroke="{INK}" stroke-width="1.8"/>'
    arrows = "".join([
        _wire(x + 34, y - 22, x + 24, y - 30, ACCENT, 1.8),
        _wire(x + 46, y - 22, x + 36, y - 30, ACCENT, 1.8),
    ])
    return "".join([body, zig, arrows, _terminal(x + 8, y), _terminal(x + 96, y)])


def _sym_button(x, y):
    """Normally-open push button between two terminals."""
    return "".join([
        _terminal(x + 8, y),
        _terminal(x + 74, y),
        _wire(x + 8, y, x + 26, y, INK, 2),
        _wire(x + 56, y, x + 74, y, INK, 2),
        _wire(x + 26, y - 12, x + 56, y - 12, INK, 2.6),
        _wire(x + 41, y - 20, x + 41, y - 12, INK, 2),
        _wire(x + 46, y - 24, x + 46, y - 16, MUTED, 1.6),
        f'<circle cx="{x + 26}" cy="{y}" r="3" fill="{INK}"/>',
        f'<circle cx="{x + 56}" cy="{y}" r="3" fill="{INK}"/>',
    ])


def _sym_pot(x, y):
    """Potentiometer: resistor body with a wiper arrow entering from above."""
    return "".join([
        _terminal(x + 8, y),
        _terminal(x + 96, y),
        f'<rect x="{x + 32}" y="{y - 13}" width="40" height="26" rx="3" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>',
        f'<path d="M{x + 52} {y - 13} l0 -16" stroke="{ACCENT}" stroke-width="2"/>',
        f'<path d="M{x + 52} {y - 25} l-5 -6 l10 0 z" fill="{ACCENT}"/>',
        _wire(x + 8, y, x + 32, y, INK, 2),
        _wire(x + 72, y, x + 96, y, INK, 2),
    ])


def _sym_buzzer(x, y):
    """Buzzer / speaker: body with sound arcs."""
    cx = x + 46
    return "".join([
        _terminal(x + 8, y),
        _wire(x + 8, y, cx - 20, y, INK, 2),
        f'<path d="M{cx - 20} {y - 16} L{cx - 20} {y + 16} L{cx + 16} {y + 6} L{cx + 16} {y - 6} Z" '
        f'fill="{PAPER}" stroke="{INK}" stroke-width="2"/>',
        f'<path d="M{cx + 24} {y - 10} q8 10 0 20" fill="none" stroke="{ACCENT}" stroke-width="2"/>',
        f'<path d="M{cx + 34} {y - 16} q13 16 0 32" fill="none" stroke="{ACCENT}" stroke-width="2"/>',
    ])


def _sym_servo(x, y):
    """Servo: gearbox body plus the 3-pin lead (PWM, +, −)."""
    parts = [f'<rect x="{x + 18}" y="{y - 18}" width="46" height="36" rx="3" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>',
             f'<circle cx="{x + 41}" cy="{y - 18}" r="9" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>',
             f'<text x="{x + 41}" y="{y + 5}" text-anchor="middle" font-size="9" class="mono" fill="{MUTED}">SG90</text>']
    for i, colour in enumerate(("#f59e0b", "#dc2626", "#4b5563")):
        parts.append(_wire(x + 64, y - 12 + i * 12, x + 88, y - 12 + i * 12, colour, 2))
    parts.append(_terminal(x + 8, y))
    return "".join(parts)


def _sym_lcd(x, y):
    """16x2 character LCD: bezel with two text rows."""
    parts = [f'<rect x="{x + 12}" y="{y - 22}" width="80" height="44" rx="4" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>',
             f'<rect x="{x + 20}" y="{y - 15}" width="52" height="30" rx="2" fill="#e0f2f1" stroke="{ACCENT}" stroke-width="1.2"/>']
    for row in range(2):
        for col in range(8):
            parts.append(f'<rect x="{x + 24 + col * 6}" y="{y - 11 + row * 12}" width="4" height="7" fill="{ACCENT}" opacity="0.55"/>')
    parts += [_terminal(x + 8, y)]
    return "".join(parts)


def _sym_display(x, y):
    """I2C OLED module."""
    return "".join([
        f'<rect x="{x + 12}" y="{y - 22}" width="80" height="44" rx="4" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>',
        f'<rect x="{x + 20}" y="{y - 16}" width="64" height="32" rx="2" fill="#0b172a"/>',
        f'<text x="{x + 52}" y="{y + 4}" text-anchor="middle" class="mono" font-size="9" fill="{TEAL}">SSD1306</text>',
        _terminal(x + 8, y),
    ])


def _sym_ultrasonic(x, y):
    """HC-SR04: two transducers on a board."""
    return "".join([
        f'<rect x="{x + 10}" y="{y - 22}" width="84" height="44" rx="3" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>',
        f'<circle cx="{x + 34}" cy="{y}" r="13" fill="#e5edf6" stroke="{INK}" stroke-width="1.8"/>',
        f'<circle cx="{x + 34}" cy="{y}" r="6" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>',
        f'<circle cx="{x + 70}" cy="{y}" r="13" fill="#e5edf6" stroke="{INK}" stroke-width="1.8"/>',
        f'<circle cx="{x + 70}" cy="{y}" r="6" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>',
        f'<text x="{x + 52}" y="{y + 19}" text-anchor="middle" class="mono" font-size="8" fill="{MUTED}">HC-SR04</text>',
        _terminal(x + 8, y),
    ])


def _sym_sensor(x, y):
    """Generic sensor module (DHT11 / PIR / BMP085 / joystick body)."""
    return "".join([
        f'<rect x="{x + 14}" y="{y - 20}" width="76" height="40" rx="4" fill="#eef4ff" stroke="{ACCENT2}" stroke-width="1.8"/>',
        f'<circle cx="{x + 52}" cy="{y}" r="12" fill="{PAPER}" stroke="{ACCENT2}" stroke-width="1.6"/>',
        f'<circle cx="{x + 52}" cy="{y}" r="5" fill="{ACCENT2}" opacity="0.35"/>',
        _terminal(x + 8, y),
    ])


def _sym_ic(x, y):
    """DIP package with legs (74HC595 etc.)."""
    parts = [f'<rect x="{x + 22}" y="{y - 20}" width="60" height="40" rx="3" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>',
             f'<path d="M{x + 40} {y - 13} a6 6 0 0 0 0 26" fill="none" stroke="{INK}" stroke-width="1.6"/>']
    for i in range(4):
        yy = y - 13 + i * 8.4
        parts.append(_wire(x + 14, yy, x + 22, yy, INK, 1.8))
        parts.append(_wire(x + 82, yy, x + 90, yy, INK, 1.8))
    parts.append(_terminal(x + 8, y))
    return "".join(parts)


def _sym_driver(x, y):
    """Motor / stepper driver board."""
    return "".join([
        f'<rect x="{x + 14}" y="{y - 21}" width="76" height="42" rx="4" fill="#fff7ed" stroke="#b45309" stroke-width="1.8"/>',
        f'<text x="{x + 52}" y="{y + 4}" text-anchor="middle" class="mono" font-size="9" fill="#92400e">DRIVER</text>',
        f'<path d="M{x + 26} {y + 12} h12 M{x + 26} {y + 12} v-6" stroke="#92400e" stroke-width="1.4" fill="none"/>',
        _terminal(x + 8, y),
    ])


def _sym_motor(x, y):
    """DC motor: circle with M and a shaft."""
    return "".join([
        f'<circle cx="{x + 52}" cy="{y}" r="19" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>',
        f'<text x="{x + 52}" y="{y + 6}" text-anchor="middle" font-size="16" font-weight="700" fill="{INK}">M</text>',
        _wire(x + 8, y, x + 33, y, INK, 2),
        _wire(x + 71, y, x + 96, y, INK, 2),
        _terminal(x + 8, y),
    ])


def _sym_matrix(x, y):
    """8x12 LED matrix (on-board)."""
    parts = [f'<rect x="{x + 12}" y="{y - 19}" width="80" height="38" rx="3" fill="#0b172a" stroke="{INK}" stroke-width="2"/>']
    for r in range(3):
        for c in range(6):
            on = (r + c) % 3 == 0
            parts.append(f'<rect x="{x + 18 + c * 11}" y="{y - 14 + r * 10}" width="7" height="7" rx="1.4" '
                         f'fill="{TEAL if on else "#1e3152"}"/>')
    parts.append(_terminal(x + 8, y))
    return "".join(parts)


def _sym_touch(x, y):
    """Capacitive touch pad with a fingertip."""
    return "".join([
        f'<rect x="{x + 26}" y="{y - 20}" width="52" height="40" rx="4" fill="#eef4ff" stroke="{ACCENT2}" stroke-width="1.8"/>',
        f'<path d="M{x + 44} {y + 4} q0 -18 10 -18 q9 0 9 12 l0 6" fill="none" stroke="{ACCENT2}" stroke-width="2.2"/>',
        _terminal(x + 8, y),
    ])


def _sym_joystick(x, y):
    """Analogue joystick: gimbal with a stick."""
    return "".join([
        f'<circle cx="{x + 52}" cy="{y + 8}" r="20" fill="#eef4ff" stroke="{ACCENT2}" stroke-width="2"/>',
        f'<circle cx="{x + 52}" cy="{y + 8}" r="7" fill="{PAPER}" stroke="{ACCENT2}" stroke-width="1.8"/>',
        f'<path d="M{x + 52} {y + 8} l14 -22" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>',
        f'<circle cx="{x + 66}" cy="{y - 14}" r="6" fill="{INK}" opacity="0.75"/>',
        _terminal(x + 8, y),
    ])


def _sym_power(x, y):
    """Supply rail symbol."""
    return "".join([
        _wire(x + 14, y - 14, x + 14, y + 14, GND, 2.4),
        _wire(x + 14, y - 14, x + 34, y - 14, "#dc2626", 2.4),
        f'<text x="{x + 40}" y="{y - 10}" class="mono" font-size="10" fill="#dc2626">VCC</text>',
        f'<text x="{x + 40}" y="{y + 16}" class="mono" font-size="10" fill="{GND}">GND</text>',
        _terminal(x + 8, y),
    ])


def _sym_serial(x, y):
    """USB-TTL / UART header."""
    parts = [f'<rect x="{x + 20}" y="{y - 20}" width="60" height="40" rx="4" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>']
    for i in range(4):
        parts.append(f'<rect x="{x + 28 + i * 13}" y="{y - 7}" width="8" height="14" rx="1.6" fill="#cbd5e1" stroke="{INK}" stroke-width="1"/>')
    parts.append(f'<text x="{x + 50}" y="{y + 18}" text-anchor="middle" class="mono" font-size="8" fill="{MUTED}">UART</text>')
    parts.append(_terminal(x + 8, y))
    return "".join(parts)


def _sym_i2c(x, y):
    """I2C bus badge."""
    return "".join([
        f'<rect x="{x + 20}" y="{y - 17}" width="60" height="34" rx="17" fill="#eff6ff" stroke="{ACCENT2}" stroke-width="1.8"/>',
        f'<text x="{x + 50}" y="{y + 4}" text-anchor="middle" class="mono" font-size="10" fill="{ACCENT2}">I2C</text>',
        _terminal(x + 8, y),
    ])


def _sym_camera(x, y):
    """Camera module."""
    return "".join([
        f'<rect x="{x + 14}" y="{y - 20}" width="76" height="40" rx="3" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>',
        f'<circle cx="{x + 52}" cy="{y}" r="14" fill="#0b172a" stroke="{INK}" stroke-width="1.6"/>',
        f'<circle cx="{x + 52}" cy="{y}" r="7" fill="{ACCENT2}" opacity="0.6"/>',
        f'<circle cx="{x + 52}" cy="{y}" r="2.6" fill="{TEAL}"/>',
        _terminal(x + 8, y),
    ])


def _sym_pad(x, y, label):
    """Pin pad used for the second and later nets of one multi-wire component.

    The box is sized from the label: a fixed width clipped "SCL (I2C)" to "SCL (I…",
    which is the one thing a schematic must never do to a terminal name.
    """
    text = _clip(label, 16)
    w = max(46, min(104, 14 + len(text) * 6.1))
    return "".join([
        _wire(x + 8, y, x + 14, y, INK, 2),
        f'<rect x="{x + 14}" y="{y - 12}" width="{w:.0f}" height="24" rx="5" fill="#eef4ff" '
        f'stroke="{ACCENT2}" stroke-width="1.6"/>',
        f'<text x="{x + 14 + w / 2:.0f}" y="{y + 4}" text-anchor="middle" class="mono" font-size="10" '
        f'fill="{ACCENT2}">{_esc(text)}</text>',
        _terminal(x + 8, y),
    ])


def _sym_module(x, y):
    """Fallback: generic 2-terminal module."""
    return "".join([
        f'<rect x="{x + 18}" y="{y - 20}" width="68" height="40" rx="4" fill="{PAPER}" stroke="{INK}" stroke-width="1.8" '
        f'stroke-dasharray="5 3"/>',
        _terminal(x + 8, y),
    ])


SYMBOLS = {
    "led": _sym_led, "rgb": _sym_rgb, "ldr": _sym_ldr, "button": _sym_button,
    "pot": _sym_pot, "buzzer": _sym_buzzer, "servo": _sym_servo, "lcd": _sym_lcd,
    "display": _sym_display, "ultrasonic": _sym_ultrasonic, "sensor": _sym_sensor,
    "ic": _sym_ic, "driver": _sym_driver, "motor": _sym_motor, "matrix": _sym_matrix,
    "touch": _sym_touch, "joystick": _sym_joystick, "power": _sym_power,
    "serial": _sym_serial, "i2c": _sym_i2c, "camera": _sym_camera, "module": _sym_module,
}


# ------------------------------------------------------------------ the sheet
def build_svg(netlist):
    """Return the SVG text for one project netlist (a wiring.json dict)."""
    pins = list(netlist.get("pins") or [])
    title = netlist.get("project") or netlist.get("slug", "Schematic")
    slug = netlist.get("slug", "")
    board = netlist.get("board", "Arduino")
    day = netlist.get("day", "")
    difficulty = netlist.get("difficulty")
    n = len(pins)

    body_h = max(n, 1) * ROW_H
    height = HEADER_H + 76 + body_h + FOOTER_H
    out = []
    add = out.append

    add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {height:.0f}" width="{W}" '
        f'height="{height:.0f}" role="img" aria-labelledby="t d">')
    add(f'<title id="t">{_esc(title)} — wiring schematic</title>')
    add(f'<desc id="d">Schematic sheet: {n} net(s) between {_esc(board)} and its components. '
        f'Generated from wiring.json; see README.md for the step-by-step hookup.</desc>')
    add('<defs><style>'
        f'text{{font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;fill:{INK}}}'
        '.mono{font-family:ui-monospace,SFMono-Regular,Menlo,monospace}'
        '.ttl{font-size:24px;font-weight:800;fill:#fff;letter-spacing:-.4px}'
        '.sub{font-size:13px;fill:#b7cae2}'
        '.kick{font-size:10.5px;letter-spacing:1.6px;fill:#6ee7d7;font-weight:700}'
        '.pin{font-size:12.5px;font-weight:700;fill:#fff}'
        '.name{font-size:13px;font-weight:700;fill:' + INK + '}'
        '.conn{font-size:11.5px;fill:' + MUTED + '}'
        '.cap{font-size:10.5px;letter-spacing:1.4px;fill:' + MUTED + ';font-weight:700}'
        '.leg{font-size:11.5px;fill:' + MUTED + '}'
        '</style></defs>')

    # ---- paper + title block
    add(f'<rect width="{W}" height="{height:.0f}" fill="{BG}"/>')
    add(f'<rect width="{W}" height="{HEADER_H}" fill="{DARK}"/>')
    add(f'<rect y="{HEADER_H}" width="{W}" height="4" fill="{TEAL}"/>')
    add(f'<text x="{MARGIN}" y="32" class="kick">SCHEMATIC SHEET · NOT TO SCALE</text>')
    add(f'<text x="{MARGIN}" y="64" class="ttl">{_esc(_clip(title, 52))}</text>')
    meta = "  ·  ".join(x for x in [day, board, (f"difficulty {difficulty}/5" if difficulty else "")] if x)
    add(f'<text x="{MARGIN}" y="88" class="sub">{_esc(_clip(meta, 74))}</text>')
    add(f'<text x="{W - MARGIN}" y="32" text-anchor="end" class="mono kick">ARDUINO ZERO TO HERO</text>')
    add(f'<text x="{W - MARGIN}" y="56" text-anchor="end" class="mono" font-size="11.5" fill="#b7cae2">'
        f'{_esc(slug)}</text>')
    add(f'<text x="{W - MARGIN}" y="78" text-anchor="end" class="mono" font-size="11" fill="#8aa4c4">'
        f'{n} net{"s" if n != 1 else ""} · rev A</text>')

    # ---- drawing frame
    frame_top = HEADER_H + 24
    add(f'<rect x="{MARGIN - 14}" y="{frame_top}" width="{W - 2 * (MARGIN - 14)}" '
        f'height="{body_h + 76:.0f}" rx="12" fill="{PAPER}" stroke="{LINE}"/>')

    if not pins:
        cy = frame_top + 78
        add(f'<rect x="{W / 2 - 210}" y="{cy - 46}" width="420" height="92" rx="10" fill="#eef3f9" stroke="#cbd8e8"/>')
        add(f'<text x="{W / 2}" y="{cy - 8}" text-anchor="middle" font-size="16" font-weight="700">No external wiring</text>')
        add(f'<text x="{W / 2}" y="{cy + 18}" text-anchor="middle" class="conn" font-size="12.5">'
            'Board on USB only — everything happens over the Serial Monitor.</text>')
        add(f'<text x="{W / 2}" y="{cy + 38}" text-anchor="middle" class="mono" font-size="11" fill="{MUTED}">'
            'see README.md for the Serial Monitor dialogue</text>')
    else:
        # ---- board outline (one block spanning every net row)
        board_top = TOP - 36
        board_bottom = TOP + (n - 1) * ROW_H + 36
        add(f'<rect x="{BOARD_X}" y="{board_top}" width="{BOARD_W}" height="{board_bottom - board_top}" '
            f'rx="14" fill="#0f2c3f" stroke="#0b172a" stroke-width="2"/>')
        # The board block is decoration, not documentation: a 7 px "USB" caption only
        # became noise once the sheet was scaled down, so the block stays plain and the
        # only text on it is the legible pin label in each row.

        seen_family = {}
        for i, pin in enumerate(pins):
            cy = TOP + i * ROW_H
            label = str(pin.get("pin", ""))
            comp = str(pin.get("component", ""))
            conn = str(pin.get("connection", ""))
            kind = classify(comp, conn)
            fam = family_of(comp).lower()
            first_of_family = fam not in seen_family
            seen_family[fam] = seen_family.get(fam, 0) + 1

            # pin tag straddling the board's right edge; the plate grows for long
            # labels such as "On-board" or "A4/SDA" instead of clipping them
            tag_text = _clip(label, 22)
            tag_fs = 12.5 if len(tag_text) <= 4 else (11 if len(tag_text) <= 7 else (9.5 if len(tag_text) <= 11 else 8.5))
            tag_w = min(BOARD_W - 16, max(PIN_TAG_W, 16 + 0.60 * tag_fs * len(tag_text)))
            tag_x = BOARD_X + BOARD_W - tag_w / 2
            add(f'<rect x="{tag_x - tag_w / 2:.1f}" y="{cy - 13:.1f}" width="{tag_w:.1f}" height="26" rx="6" '
                f'fill="{ACCENT}"/>')
            add(f'<text x="{tag_x:.1f}" y="{cy + 4:.1f}" text-anchor="middle" class="pin mono" '
                f'style="font-size:{tag_fs}px">{_esc(tag_text)}</text>')

            # net wire (board pin stub -> component terminal)
            add(_wire(WIRE_START, cy, SYM_X + 8, cy))
            add(_dot(WIRE_START + 4, cy))

            res = resistor_value(comp, conn)
            if res and kind in ("led", "rgb", "ldr"):
                add(_resistor(612, cy, res))

            # net labels: component above the wire, connection detail below it
            add(f'<text x="{NAME_X}" y="{cy - 9:.1f}" class="name">{_esc(_clip(comp, 58))}</text>')
            if conn:
                add(f'<text x="{NAME_X}" y="{cy + 17:.1f}" class="conn">{_esc(_clip(conn, 56))}</text>')

            # component symbol — drawn once per component, then a labelled pad per extra net
            if first_of_family:
                add(SYMBOLS.get(kind, _sym_module)(SYM_X, cy))
            else:
                signal_name = " ".join(comp.split()[len(family_of(comp).split()):]).strip(" :-—")
                add(_sym_pad(SYM_X, cy, signal_name or label))

            # return path: earth symbol for grounded nets, launch dot otherwise
            grounded = is_grounded(conn, comp) and first_of_family
            if grounded:
                add(_wire(SYM_X + SYM_W - 8, cy, GND_X - 2, cy, GND, 2.2))
                add(_ground_symbol(GND_X, cy - 2))
                add(f'<text x="{GND_X + 18}" y="{cy + 4}" class="mono" font-size="10" fill="{GND}">GND</text>')
            elif first_of_family:
                add(_wire(SYM_X + SYM_W - 8, cy, SYM_X + SYM_W + 14, cy, SIG, 2.2))
                add(f'<circle cx="{SYM_X + SYM_W + 14}" cy="{cy}" r="3" fill="{SIG}"/>')

        # column captions
        add(f'<text x="{BOARD_X}" y="{TOP - 54}" class="mono cap">BOARD · {_esc(short_board(board))}</text>')
        add(f'<text x="{NAME_X}" y="{TOP - 54}" class="mono cap">COMPONENT · CONNECTION</text>')
        add(f'<text x="{GND_X}" y="{TOP - 54}" text-anchor="middle" class="mono cap">RETURN</text>')

    # ---- legend / footer
    ly = frame_top + body_h + 40
    add(_wire(MARGIN, ly + 16, W - MARGIN, ly + 16, LINE, 1.4))

    lx = MARGIN + 6
    add(_wire(lx, ly + 46, lx + 46, ly + 46))
    add(f'<text x="{lx + 56}" y="{ly + 50}" class="leg">signal net</text>')
    lx += 150
    add(_wire(lx, ly + 46, lx + 40, ly + 46, GND, 2.2))
    add(_ground_symbol(lx + 40, ly + 44))
    add(f'<text x="{lx + 60}" y="{ly + 50}" class="leg">ground reference</text>')
    lx += 200
    add(_resistor(lx + 26, ly + 46, "Ω", label_inside=True))
    add(f'<text x="{lx + 62}" y="{ly + 50}" class="leg">series resistor</text>')

    notes = [
        "Wires run from a labelled board pin to the component terminal; the rule under each",
        "row states the physical connection. Share GND with any external supply, and never",
        "power motors, servos or LED strips from an I/O pin (see WIRING_GUIDE.md).",
    ]
    ny = ly + 92
    for line in notes:
        add(f'<text x="{MARGIN + 6}" y="{ny}" class="leg">{_esc(line)}</text>')
        ny += 17

    # --- CAD-style title block (bottom right)
    tb_w, tb_h = 340, 74
    tb_x, tb_y = W - MARGIN - tb_w, ly + 30
    add(f'<rect x="{tb_x}" y="{tb_y}" width="{tb_w}" height="{tb_h}" rx="4" fill="{PAPER}" '
        f'stroke="{LINE}"/>')
    rows = [("PROJECT", f"{slug}"), ("SOURCE", f"{slug}.ino · wiring.json · README.md"),
            ("SHEET", f"{n} net{'s' if n != 1 else ''} · rev A · tools/schematic.py")]
    for i, (key, value) in enumerate(rows):
        ry = tb_y + 20 + i * 22
        if i:
            add(_wire(tb_x, ry - 14, tb_x + tb_w, ry - 14, LINE, 1))
        add(f'<text x="{tb_x + 12}" y="{ry}" class="mono cap" font-size="8.5">{key}</text>')
        add(f'<text x="{tb_x + 92}" y="{ry}" class="mono" font-size="10" fill="{INK}">'
            f'{_esc(_clip(value, 40))}</text>')

    add("</svg>")
    return "\n".join(out)


def build_netlist_svg(pin_table, board, title, slug, day="", difficulty=None):
    """Convenience wrapper used by the older generator entry point."""
    return build_svg({
        "project": title, "slug": slug, "board": board, "day": day,
        "difficulty": difficulty,
        "pins": [{"pin": p, "component": c, "connection": w} for p, c, w in pin_table],
    })
