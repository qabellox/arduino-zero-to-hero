"""CI QA for Arduino Zero to Hero — no Arduino toolchain required.

Checks:
- 71 canonical sketches present with .ino + README.md
- balanced delimiters (strings/comments respected)
- all relative Markdown links resolve
- no hardcoded WiFi credentials or secrets.h committed
- no vendored third-party library folders
"""
import os, sys, re, json
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOKEN = re.compile(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|/\*.*?\*/|//[^\n]*', re.S)

def check():
    errors = []
    manifest = json.load(open(os.path.join(ROOT, "manifest.json"), encoding="utf-8"))
    if len(manifest) != 71:
        errors.append(f"expected 71 canonical sketches, found {len(manifest)}")
    slugs = [m["slug"] for m in manifest]
    if len(set(slugs)) != len(slugs):
        errors.append("duplicate slugs in manifest.json")

    texts = []
    for dp, dns, fns in os.walk(ROOT):
        dns[:] = [d for d in dns if d not in (".git", "__pycache__")]
        for fn in fns:
            p = os.path.join(dp, fn)
            rel = os.path.relpath(p, ROOT).replace("\\", "/")
            if os.path.splitext(fn)[1].lower() in (".ino", ".md", ".h", ".cpp", ".pde", ".py", ".json", ".yml", ".html", ".css", ".cff"):
                texts.append((rel, open(p, encoding="utf-8", errors="replace").read()))

    for m in manifest:
        folder = os.path.join(ROOT, m["path"])
        ino = os.path.join(folder, m["slug"] + ".ino")
        rd = os.path.join(folder, "README.md")
        if not os.path.isfile(ino):
            errors.append(f"{m['slug']}: missing .ino")
            continue
        if not os.path.isfile(rd):
            errors.append(f"{m['slug']}: missing README.md")
        txt = open(ino, encoding="utf-8").read()
        body = TOKEN.sub(lambda x: x.group(0) if x.group(0)[0] in ('"', "'") else "", txt)
        for a, b in [("{", "}"), ("(", ")"), ("[", "]")]:
            if body.count(a) != body.count(b):
                errors.append(f"{m['slug']}: unbalanced {a}{b} ({body.count(a)} vs {body.count(b)})")
        svg = os.path.join(folder, "wiring.svg")
        net = os.path.join(folder, "wiring.json")
        if not os.path.isfile(svg):
            errors.append(f"{m['slug']}: missing wiring.svg")
        else:
            try:
                ET.parse(svg)
            except ET.ParseError as exc:
                errors.append(f"{m['slug']}: invalid wiring.svg ({exc})")
        if not os.path.isfile(net):
            errors.append(f"{m['slug']}: missing wiring.json")
        else:
            try:
                data = json.load(open(net, encoding="utf-8"))
                if data.get("slug") != m["slug"] or "pins" not in data:
                    errors.append(f"{m['slug']}: wiring.json mismatch")
            except json.JSONDecodeError as exc:
                errors.append(f"{m['slug']}: invalid wiring.json ({exc})")

    for rel, txt in texts:
        if rel.endswith(".md"):
            base = os.path.dirname(os.path.join(ROOT, rel))
            for m in re.finditer(r'\]\(([^)#]+)(?:#[^)]*)?\)', txt):
                target = m.group(1)
                if target.startswith(("http://", "https://", "mailto:")):
                    continue
                if not os.path.exists(os.path.normpath(os.path.join(base, target))):
                    errors.append(f"{rel}: broken link {target}")
        if rel.endswith("secrets.h"):
            errors.append(f"{rel}: real secrets file committed")
        if rel != "tools/qa.py":  # this file holds the detection patterns themselves
            for pat in (r'WE_A05874', r'n6705662', r'SECRET_(SSID|PASS|WRITE_APIKEY)'):
                if re.search(pat, txt):
                    errors.append(f"{rel}: credential-like string found ({pat})")

    if os.path.isdir(os.path.join(ROOT, "libraries")):
        errors.append("vendored libraries/ folder must not be committed")
    return errors

if __name__ == "__main__":
    errs = check()
    if errs:
        print("QA FAILED:")
        for e in errs:
            print(" -", e)
        sys.exit(1)
    print("QA PASSED: 71 sketches, 71 SVG wiring diagrams, 71 netlists, balanced syntax, all links valid, no credentials, no vendored libraries.")
