"""The schematic index is the fallback that has to work when nothing else does.

It draws every sheet as inline SVG inside an HTML document, so there is no image
request, no content type and no decoder in the path. These tests keep it complete
and keep it in sync with the committed sheets.
"""
import os
import re

import build_gallery


def page():
    return build_gallery.render()


def test_page_is_valid_looking_html():
    html = page()
    assert html.startswith("<!doctype html>")
    assert html.count("<html") == 1 and html.count("</html>") == 1
    assert html.rstrip().endswith("</html>")
    for tag in ("head", "body", "main", "header", "footer", "nav"):
        opened = len(re.findall(rf"<{tag}(?:\s|>)", html))
        assert opened == html.count(f"</{tag}>"), f"unbalanced <{tag}>"


def test_every_sheet_is_drawn_inline(manifest):
    html = page()
    assert html.count("<svg") == len(manifest) == 71
    for entry in manifest:
        assert entry["slug"] in html, f"{entry['slug']} missing from the index"


def test_no_image_files_are_referenced():
    """The whole point: no <img>, no external asset, nothing to serve or decode."""
    html = page()
    assert "<img" not in html
    assert not re.search(r"url\(['\"]?https?://", html)
    assert 'src="http' not in html


def test_ids_are_unique_for_assistive_technology():
    html = page()
    ids = re.findall(r'\sid="([^"]+)"', html)
    assert len(ids) == len(set(ids)), "duplicate id in the index"

    # every aria-labelledby must resolve
    for ref in re.findall(r'aria-labelledby="([^"]+)"', html):
        for token in ref.split():
            assert f'id="{token}"' in html, f"aria-labelledby points at missing id {token}"


def test_style_block_is_deduplicated():
    html = page()
    assert html.count(".leg{") == 1, "the sheet stylesheet should appear once"
    assert "<defs><style>" not in html, "per-sheet style blocks should be stripped"


def test_gallery_is_reproducible():
    assert page() == page()


def test_gallery_covers_every_sheet(root, manifest):
    folders = {stage for stage, _, _ in build_gallery.projects()}
    assert folders == {e["stage"] for e in manifest}
    for entry in manifest:
        assert os.path.isfile(os.path.join(root, entry["path"], "wiring.svg"))


def test_committed_gallery_matches_the_generator(root):
    committed = open(os.path.join(root, "docs", "schematics.html"), encoding="utf-8").read()
    assert committed == page(), "docs/schematics.html is stale — run tools/build_gallery.py"


def test_links_point_at_existing_project_files(root, manifest):
    html = page()
    for entry in manifest:
        for name in ("README.md", "wiring.json", "wiring.svg", "wiring.png",
                     entry["slug"] + ".ino"):
            assert f"{entry['path']}/{name}" in html, f"index does not link {entry['path']}/{name}"
            assert os.path.isfile(os.path.join(root, entry["path"], name)), f"missing {name}"


def test_every_class_used_by_the_sheets_has_a_rule():
    """The per-sheet <style> is stripped and served once from the page head.

    If a sheet starts using a class the page does not define, its labels silently
    lose their colour and size — the failure this test exists to catch.
    """
    html = page()
    style = re.search(r"<style>(.*?)</style>", html, re.S).group(1)
    used = set()
    for m in re.finditer(r'class="([^"]+)"', html):
        used.update(m.group(1).split())
    defined = set(re.findall(r"\.([a-zA-Z][\w-]*)\s*[{,]", style))
    assert used <= defined, f"classes with no rule: {sorted(used - defined)}"


def test_sheet_styles_are_present():
    html = page()
    for rule in (".ttl{", ".kick{", ".name{", ".conn{", ".cap{", ".leg{", ".mono{",
                 ".padlabel{", ".sans{"):
        assert rule in html, f"missing sheet style {rule}"
