"""The per-project interactive pages: present, self-contained, and actually live.

These tests are about the promises the pages make:

* one page per project, at the path of the project's own folder;
* the drawing on it is the committed sheet, not a copy that can drift;
* it loads nothing from anywhere else, so no network can break it;
* the behaviour is wired to the netlist — a control that lights nothing is a lie;
* it is reachable with a keyboard and announces its state to a screen reader.
"""
import json
import os
import re
import subprocess
import sys

import pytest

import build_interactive


def page_path(root, entry):
    return os.path.join(root, "docs", entry["path"], "index.html")


def page(root, entry):
    with open(page_path(root, entry), encoding="utf-8") as fh:
        return fh.read()


def model_of(html):
    blob = re.search(r"var M = (\{.*?\});\n", html, re.S).group(1)
    return json.loads(blob)


def test_every_project_has_a_page(root, manifest):
    missing = [e["slug"] for e in manifest if not os.path.isfile(page_path(root, e))]
    assert missing == [], f"projects without an interactive page: {missing}"


def test_every_page_carries_its_committed_sheet(root, manifest):
    """The page must contain the committed wiring.svg, so it cannot show a stale drawing."""
    offenders = []
    for entry in manifest:
        svg = open(os.path.join(root, entry["path"], "wiring.svg"), encoding="utf-8").read()
        svg = re.sub(r"<\?xml[^>]*\?>\s*", "", svg)
        # the page keeps the sheet verbatim but marks the group as interactive
        svg = svg.replace('role="img" aria-labelledby="t d"',
                          'role="group" aria-labelledby="t d"')
        if svg.strip() not in page(root, entry):
            offenders.append(entry["slug"])
    assert offenders == [], f"pages not showing their committed sheet: {offenders}"


def test_pages_load_nothing_from_outside_the_repository(root, manifest):
    """No image, font, script or stylesheet may come from another host."""
    bad = []
    for entry in manifest:
        html = page(root, entry)
        for needle in ('src="http', "@import url(http", '<link rel="stylesheet" href="http'):
            if needle in html:
                bad.append((entry["slug"], needle))
    assert bad == [], f"external assets in the pages: {bad}"


def test_every_page_is_deterministic(root, manifest):
    for entry in manifest:
        netlist = json.load(open(os.path.join(root, entry["path"], "wiring.json"),
                                 encoding="utf-8"))
        first = build_interactive.build_page(entry, netlist)
        second = build_interactive.build_page(entry, netlist)
        assert first == second, f"{entry['slug']}: page generation is not deterministic"


def test_pages_are_stale_checked(root):
    result = subprocess.run([sys.executable, os.path.join(root, "tools", "build_interactive.py"),
                             "--check"], capture_output=True, text=True, cwd=root)
    assert result.returncode == 0, result.stdout + result.stderr


def test_every_control_reaches_something(root, manifest):
    """A button that lights nothing would be a lie: inputs must feed an output."""
    inert = []
    for entry in manifest:
        rows = model_of(page(root, entry))["rows"]
        inputs = [r for r in rows if r["role"] == "in"]
        outputs = [r for r in rows if r["role"] == "out"]
        if inputs and outputs:
            for row in inputs:
                if not row.get("feeds"):
                    inert.append((entry["slug"], row["ref"] or row["name"]))
    assert inert == [], f"controls that light nothing: {inert}"


def test_every_output_traceable_to_a_control(root, manifest):
    orphans = []
    for entry in manifest:
        rows = model_of(page(root, entry))["rows"]
        inputs = [r for r in rows if r["role"] == "in"]
        outputs = [r for r in rows if r["role"] == "out"]
        if inputs and outputs:
            for row in outputs:
                if not row["drives"]:
                    orphans.append((entry["slug"], row["ref"] or row["name"]))
    assert orphans == [], f"outputs no control can reach: {orphans}"


def test_pages_are_keyboard_and_screen_reader_ready(root, manifest):
    missing = []
    for entry in manifest:
        html = page(root, entry)
        for needle, why in (("tabindex", "not focusable"),
                            ('setAttribute("role", "button")', "no button role"),
                            ("aria-live", "no live region"),
                            ("aria-pressed", "no pressed state"),
                            ("prefers-reduced-motion", "no reduced-motion rule"),
                            ("getScreenCTM", "no drag handling")):
            if needle not in html:
                missing.append((entry["slug"], why))
    assert missing == [], f"accessibility gaps: {missing[:5]}"


def test_script_is_valid_javascript(root, manifest):
    """`node --check` on the inline script: a syntax error would blank the page."""
    node = subprocess.run(["which", "node"], capture_output=True, text=True)
    if node.returncode != 0:
        pytest.skip("node is not installed")
    entry = manifest[0]
    html = page(root, entry)
    script = re.search(r"<script>(.*?)</script>", html, re.S).group(1)
    tmp = os.path.join(root, ".pytest-script.js")
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(script)
    try:
        result = subprocess.run(["node", "--check", tmp], capture_output=True, text=True)
    finally:
        os.unlink(tmp)
    assert result.returncode == 0, result.stderr


def test_each_page_links_back_and_forth(root, manifest):
    """No dead ends: every page links the index, the site, the folder and its neighbours."""
    problems = []
    for pos, entry in enumerate(manifest):
        html = page(root, entry)
        need = ["schematics.html#", "/sketches/", "github.com/qabellox/arduino-zero-to-hero"]
        for needle in need:
            if needle not in html:
                problems.append((entry["slug"], needle))
        if pos + 1 < len(manifest):
            nxt = manifest[pos + 1]
            if f"/sketches/{nxt['stage']}/{nxt['slug']}/" not in html:
                problems.append((entry["slug"], "no next link"))
        if pos:
            prev = manifest[pos - 1]
            if f"/sketches/{prev['stage']}/{prev['slug']}/" not in html:
                problems.append((entry["slug"], "no previous link"))
    assert problems == [], f"navigation gaps: {problems[:5]}"


def test_wireless_projects_explain_themselves(root, manifest):
    """A Serial-only sketch has no rows; the page must say why the sheet is empty."""
    for entry in manifest:
        netlist = json.load(open(os.path.join(root, entry["path"], "wiring.json"),
                                 encoding="utf-8"))
        if netlist.get("pins"):
            continue
        html = page(root, entry)
        assert 'data-empty="1"' in html, f"{entry['slug']}: empty sheet with no explanation"
        assert "Serial Monitor" in html, f"{entry['slug']}: no Serial Monitor note"
