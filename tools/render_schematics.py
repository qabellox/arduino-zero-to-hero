"""Regenerate every project's ``wiring.svg`` schematic from its ``wiring.json``.

This is the reproducible, source-tree-independent half of the pipeline: it needs
nothing but the committed netlists and manifest, so anybody can rebuild and
verify the drawings (the full ``tools/build_repo.py`` needs the original
``D:\\Esp32\\Arduino`` sketchbook, which is not part of the repository).

    python tools/render_schematics.py            # rewrite every wiring.svg
    python tools/render_schematics.py --check    # exit 1 if a sheet is out of date
    python tools/render_schematics.py --only day-23-radar-processing
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from schematic import build_svg  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def projects(manifest=None):
    """Yield (folder, netlist_dict) for every project that has a wiring.json."""
    manifest = manifest or json.load(open(os.path.join(ROOT, "manifest.json"), encoding="utf-8"))
    by_path = {m["path"]: m for m in manifest}
    out = []
    for dp, dns, fns in os.walk(os.path.join(ROOT, "sketches")):
        dns[:] = sorted(d for d in dns if not d.startswith("."))
        if "wiring.json" not in fns:
            continue
        rel = os.path.relpath(dp, ROOT).replace("\\", "/")
        net = json.load(open(os.path.join(dp, "wiring.json"), encoding="utf-8"))
        meta = by_path.get(rel, {})
        # manifest metadata wins so the sheet header can never disagree with the site/README
        for key in ("slug", "title", "board", "day", "difficulty"):
            if key in meta:
                net["project" if key == "title" else key] = meta[key]
        out.append((rel, net))
    return sorted(out)


def render(folder, netlist):
    return build_svg(netlist)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="verify instead of writing")
    ap.add_argument("--only", help="limit to one project slug or folder")
    args = ap.parse_args(argv)

    stale, written, checked = [], 0, 0
    for folder, net in projects():
        if args.only and args.only not in (folder, net.get("slug")):
            continue
        path = os.path.join(ROOT, folder, "wiring.svg")
        svg = render(folder, net)
        checked += 1
        current = open(path, encoding="utf-8").read() if os.path.isfile(path) else ""
        if current != svg:
            stale.append(folder)
            if not args.check:
                with open(path, "w", encoding="utf-8", newline="\n") as f:
                    f.write(svg)
                written += 1
    if args.check:
        if stale:
            print("SCHEMATICS OUT OF DATE:")
            for s in stale:
                print(" -", s)
            print("Run: python tools/render_schematics.py")
            return 1
        print(f"schematics OK: {checked} sheets match tools/schematic.py")
        return 0
    print(f"regenerated {written} of {checked} schematic sheet(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
