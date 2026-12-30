"""The committed artefacts must equal what the generators produce.

These are the tests that keep the portfolio honest: any hand edit to a generated
README, site, stage index or schematic fails here until the generator is changed
(or the artefact is regenerated).
"""
import json
import os

import build_docs
import build_site
import build_stage_indexes
import render_schematics
from schematic import build_svg


def read(root, rel):
    path = os.path.join(root, *rel.split("/"))
    return open(path, encoding="utf-8").read() if os.path.isfile(path) else ""


def test_root_docs_match_generator(root):
    for name, content in build_docs.DOCS:
        assert read(root, name) == content.strip() + "\n", f"{name} is stale — run tools/build_docs.py"


def test_stage_indexes_match_generator(root):
    for rel, content in build_stage_indexes.render().items():
        assert read(root, rel) == content, f"{rel} is stale — run tools/build_stage_indexes.py"


def test_site_matches_generator(root):
    assert read(root, "docs/index.html") == build_site.render()


def test_schematics_match_generator(root):
    stale = [folder for folder, net in render_schematics.projects()
             if read(root, folder + "/wiring.svg") != build_svg(net)]
    assert stale == [], f"stale schematics: {stale}"


def test_schematics_cover_every_project(root):
    folders = {folder for folder, _ in render_schematics.projects()}
    manifest = json.load(open(os.path.join(root, "manifest.json"), encoding="utf-8"))
    assert folders == {m["path"] for m in manifest}


def test_docs_render_is_deterministic():
    assert build_docs.DOCS == build_docs.DOCS
    assert build_site.render() == build_site.render()


def test_generated_docs_never_contain_placeholder_zeros(root):
    """A regression guard: build_docs once rewrote the audit with 0 values."""
    audit = read(root, "REPLICATION_AUDIT.md")
    assert "| Total files | 2,717 |" in audit
    assert "| Duplicate clusters | 0 |" not in audit
    assert "0 files / 0 bytes" not in audit
