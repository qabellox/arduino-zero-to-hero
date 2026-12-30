"""Per-project SVG wiring sheet + machine-readable netlist.

Everything is derived from the same catalog pin table that generates the .ino
header and the README pin map, so the diagram cannot drift from the code.

The drawing itself lives in :mod:`schematic` (a real schematic-style sheet with
symbols, wires and a title block).  This module keeps the historical generator
entry points that ``tools/build_repo.py`` calls, and the netlist writer.
"""
import html
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from schematic import build_netlist_svg  # noqa: E402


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
    """Schematic sheet for one catalog entry (delegates to :mod:`schematic`)."""
    return build_netlist_svg(
        e.get("pins", []),
        board=e["board"],
        title=e["title"],
        slug=e["slug"],
        day=e.get("day", ""),
        difficulty=e.get("difficulty"),
    )
