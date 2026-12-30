"""Tests for the SVG -> PNG preview step.

The preview exists because an inline SVG in a README does not render reliably
(GitHub proxies it, mobile clients drop it, chat clients show XML). A broken
preview is the exact failure this step prevents, so the checks around it matter.
"""
import os
import struct

import pytest

import rasterize_schematics as rs


def write_png(path, width, height):
    ihdr = struct.pack(">II", width, height) + b"\x08\x02\x00\x00\x00"
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n")
        f.write(struct.pack(">I", 13) + b"IHDR" + ihdr + b"\x00\x00\x00\x00")
        f.write(b"\x00\x00\x00\x00IEND\xaeB`\x82")


def test_png_size_reads_the_header(tmp_path):
    path = tmp_path / "a.png"
    write_png(path, 1240, 897)
    assert rs.png_size(path) == (1240, 897)


def test_png_size_rejects_non_png(tmp_path):
    path = tmp_path / "a.png"
    path.write_bytes(b"<svg></svg>")
    assert rs.png_size(path) is None


def test_png_size_rejects_a_truncated_file(tmp_path):
    path = tmp_path / "a.png"
    path.write_bytes(b"\x89PNG\r\n\x1a\n")
    assert rs.png_size(path) is None


def test_svg_size_is_read_from_the_root_element(tmp_path):
    path = tmp_path / "a.svg"
    path.write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1040 752" '
                    'width="1040" height="752"></svg>')
    assert rs.svg_size(path) == (1040.0, 752.0)


def test_expected_png_size_scales_with_the_target_width(tmp_path):
    path = tmp_path / "a.svg"
    path.write_text('<svg width="1040" height="752"></svg>')
    assert rs.expected_png_size(path) == (rs.TARGET_WIDTH, round(752 * rs.TARGET_WIDTH / 1040))


def test_every_project_has_a_matching_preview():
    missing, stale, broken = rs.check()
    assert missing == [] and broken == [], f"missing={missing} broken={broken}"
    assert stale == [], f"stale previews (dimensions differ from the sheet): {stale}"


def test_every_project_links_its_live_sheet(root, manifest):
    """The README must offer the rendered page: an image can fail to preview, a URL
    that GitHub Pages serves cannot."""
    offenders = []
    for entry in manifest:
        readme = os.path.join(root, entry["path"], "README.md")
        text = open(readme, encoding="utf-8").read()
        if f"schematics.html#{entry['slug']}" not in text:
            offenders.append(entry["slug"])
    assert offenders == [], f"READMEs not linking their live sheet: {offenders}"


def test_no_document_depends_on_an_external_image(root):
    """Shields.io badges rendered as broken icons on networks that block them."""
    import glob
    import re
    bad = []
    for pattern in ("*.md", "sketches/**/*.md", "docs/*.html", "tools/*.md"):
        for path in glob.glob(os.path.join(root, pattern), recursive=True):
            text = open(path, encoding="utf-8").read()
            for m in re.finditer(r"!\[[^\]]*\]\((https?://[^)]+)\)", text):
                bad.append((os.path.relpath(path, root), m.group(1)))
    assert bad == [], f"external images (they break on filtered networks): {bad}"


def test_sheets_are_discovered_for_every_project(manifest):
    folders = {os.path.relpath(folder, rs.ROOT).replace(os.sep, "/") for folder, _, _ in rs.sheets()}
    assert folders == {e["path"] for e in manifest}
