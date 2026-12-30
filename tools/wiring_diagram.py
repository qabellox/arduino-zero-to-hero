"""Generate a per-project SVG wiring sheet and a machine-readable netlist.

Everything is derived from the same catalog pin table that generates the .ino header
and README pin map, so the diagram cannot drift from the code.
"""
import html, json, re

def _esc(s):
    return html.escape(str(s), quote=True)

def build_netlist(e, headers):
    return {
        "project": e["title"],
        "slug": e["slug"],
        "original_source": e["orig"],
        "day": e["day"],
        "board": e["board"],
        "difficulty": e["difficulty"],
        "libraries": e.get("libraries", []),
        "headers": headers,
        "pins": [{"pin": p, "component": c, "connection": w} for p, c, w in e.get("pins", [])],
        "wiring_steps": e.get("wiring", []),
        "serial_usage": e.get("serial_usage", ""),
        "note": "Wiring map derived from the sketch source. Check polarity and share ground with any external supply.",
    }

def build_svg(e):
    pins = e.get("pins", [])
    row_h = 54
    top = 138
    body_h = max(len(pins), 1) * row_h
    height = top + body_h + 132
    board = _esc(e["board"])
    title = _esc(e["title"])
    subtitle = f"{_esc(e['day'])}  ·  Difficulty {e['difficulty']}/5  ·  Generated from the sketch pin map"

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1040 {height}" width="1040" height="{height}" role="img" aria-label="Wiring diagram for {title}">',
        '<defs><style>',
        'text{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;fill:#0f172a}',
        '.mono{font-family:ui-monospace,SFMono-Regular,Menlo,monospace}',
        '.hdr{fill:#fff;font-weight:700}',
        '.small{font-size:12px;fill:#526179}',
        '.label{font-size:12.5px;fill:#164e63}',
        '.pin{font-size:13px;font-weight:700;fill:#0b3b46}',
        '.comp{font-size:13px;font-weight:600}',
        '.conn{font-size:11.5px;fill:#475569}',
        '</style></defs>',
        f'<rect x="0" y="0" width="1040" height="{height}" fill="#f7f9fc"/>',
        f'<rect x="0" y="0" width="1040" height="104" fill="#0b172a"/>',
        f'<rect x="0" y="100" width="1040" height="4" fill="#4fd1c5"/>',
        f'<text x="36" y="42" class="hdr" font-size="23">{title}</text>',
        f'<text x="36" y="74" font-size="13" fill="#b7cae2">{subtitle}</text>',
        f'<text x="1004" y="74" text-anchor="end" font-size="12" fill="#6ee7d7" class="mono">ARDUINO ZERO TO HERO</text>',
        '<rect x="24" y="120" width="992" height="' + str(body_h + 78) + '" rx="12" fill="#ffffff" stroke="#dfe6f0"/>',
    ]

    if not pins:
        parts += [
            '<rect x="260" y="220" width="520" height="130" rx="12" fill="#eef3f9" stroke="#cbd8e8"/>',
            '<text x="520" y="276" text-anchor="middle" font-size="18" font-weight="700">No external wiring</text>',
            '<text x="520" y="308" text-anchor="middle" font-size="14" fill="#526179">Connect the board by USB and use Serial Monitor — see README.md.</text>',
        ]
    else:
        # Column headings
        parts += [
            '<text x="48" y="' + str(top - 10) + '" class="mono small" font-size="11.5" letter-spacing="1.2">BOARD / PIN</text>',
            '<text x="470" y="' + str(top - 10) + '" class="mono small" font-size="11.5" letter-spacing="1.2">CONNECTION</text>',
            '<text x="750" y="' + str(top - 10) + '" class="mono small" font-size="11.5" letter-spacing="1.2">COMPONENT</text>',
        ]
        for i, (pin, comp, conn) in enumerate(pins):
            y = top + i * row_h
            mid = y + 22
            parts += [
                f'<rect x="44" y="{y}" width="286" height="44" rx="8" fill="#f0f9f8" stroke="#b6e3de"/>',
                f'<rect x="54" y="{y + 8}" width="76" height="28" rx="6" fill="#0d6e6e"/>',
                f'<text x="92" y="{y + 27}" text-anchor="middle" class="pin mono" fill="#ffffff">{_esc(pin)}</text>',
                f'<text x="140" y="{y + 27}" font-size="12" fill="#334155">{_esc(board[:30])}</text>',
                f'<line x1="330" y1="{mid}" x2="720" y2="{mid}" stroke="#94a3b8" stroke-width="2"/>',
                f'<circle cx="330" cy="{mid}" r="4" fill="#0d6e6e"/>',
                f'<circle cx="720" cy="{mid}" r="4" fill="#1d4ed8"/>',
                f'<rect x="420" y="{y + 4}" width="280" height="36" rx="6" fill="#f7f9fc"/>',
                f'<text x="430" y="{y + 26}" class="conn">{_esc(conn[:44])}</text>',
                f'<rect x="720" y="{y}" width="280" height="44" rx="8" fill="#eef4ff" stroke="#c7d8f5"/>',
                f'<text x="734" y="{y + 27}" class="comp">{_esc(comp[:38])}</text>',
            ]

    # Rails + footer
    ry = top + body_h + 14
    parts += [
        f'<line x1="44" y1="{ry}" x2="996" y2="{ry}" stroke="#e2e8f0"/>',
        f'<rect x="44" y="{ry + 14}" width="110" height="26" rx="5" fill="#dc2626"/>',
        f'<text x="99" y="{ry + 32}" text-anchor="middle" class="mono" font-size="12" font-weight="700" fill="#fff">5 V / VCC</text>',
        f'<rect x="164" y="{ry + 14}" width="110" height="26" rx="5" fill="#1e293b"/>',
        f'<text x="219" y="{ry + 32}" text-anchor="middle" class="mono" font-size="12" font-weight="700" fill="#fff">GND</text>',
        f'<text x="292" y="{ry + 32}" font-size="12" fill="#475569">Power LEDs through a resistor; power motors, servos and LED strips from an external supply with common GND.</text>',
        f'<text x="44" y="{height - 16}" class="mono small">wiring.svg · generated from the same pin table as {_esc(e["slug"])}.ino · see README.md for step-by-step assembly</text>',
        '</svg>',
    ]
    return "\n".join(parts)
