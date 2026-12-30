"""Generate the self-contained GitHub Pages portfolio site in docs/index.html."""
import os, json, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = "https://github.com/qabellox/arduino-zero-to-hero"
def R(path, kind="blob"):
    return f"{REPO}/{kind}/main/{path}"
manifest = json.load(open(os.path.join(ROOT, "manifest.json"), encoding="utf-8"))
# pulled from the audit inventory so the site cannot quote a stale number
_audit = json.load(open(os.path.join(ROOT, "tools", "data", "source_inventory.json"),
                        encoding="utf-8"))
SRC_STAT = f"{_audit['source']['files']:,}"
RED_STAT = f"{_audit['duplicates']['redundant_files']}"
STAGES = [
    ("01-digital-io", "Digital I/O & Decisions", "1–2", "~4 h", "Buttons, LEDs, pull-ups, edge detection, debounce"),
    ("02-analog-pwm-serial", "Analog, PWM & Serial", "1–3", "~10 h", "ADC, dividers, PWM, loops, functions, arrays, sound"),
    ("03-actuators-sensors", "Actuators, Motors & Sensors", "1–3", "~10 h", "Servos, joystick, DC/stepper motors, shift register, DHT11, PIR"),
    ("04-displays-comm", "Displays & Serial Protocols", "2–5", "~10 h", "LCD, IR remote, I2C OLED, ultrasonic, BMP085 altimeter"),
    ("05-matrix-games", "Embedded Graphics & Games", "2–5", "~8 h", "UNO R4 WiFi matrix, bitmaps, frame buffers, 5-level AI Pong"),
    ("06-iot-capstones", "IoT, Touch & Capstones", "3–5", "~12 h", "WiFiS3 UDP, capacitive touch, NeoPixel, ESP32-CAM, hackathons"),
]
CAPSTONES = [
    ("day-23-radar-processing", "Sweeping Ultrasonic Radar", "HC-SR04 + servo sweep → `.`-terminated CSV over Serial → live Processing radar plot. Sensor-to-desktop data engineering."),
    ("day-37-barometric-altimeter", "Barometric Altimeter", "BMP085 I2C sensor fusion, barometric physics formula, 95%/5% exponential smoothing and an OLED instrument UI."),
    ("day-28-1-ai-ping-pong-oled", "5-Level AI Ping Pong", "~600 lines: AI opponent, 5 difficulty levels, `millis()` debounce, countdowns, power-up effects, OLED HUD with graceful fallback."),
    ("hackathon-asteroid-impact-sim", "Asteroid Impact Simulator", "Dual-potentiometer energy model, 16-pixel WS2812 green→red ramp, tonal alerts and an OLED impact dashboard."),
    ("esp32-cam-web-server", "ESP32-CAM Web Streamer", "OV2640/OV3660 camera, PSRAM-aware frame buffers, HTTP/MJPEG streaming, credential hygiene via `secrets.h`."),
]
cap_by_slug = {m["slug"]: m for m in manifest}

stage_cards = "\n".join(
    f'''<article class="stage">
      <div class="stage-top"><span class="stage-no">0{i+1}</span><span class="diff">Difficulty {diff} · {hours}</span></div>
      <h3>{html.escape(title)}</h3>
      <p>{html.escape(topics)}</p>
      <a class="stage-link" href="{R('sketches/' + sid, 'tree')}">Browse {sum(1 for m in manifest if m["stage"] == sid)} sketches →</a>
    </article>''' for i, (sid, title, diff, hours, topics) in enumerate(STAGES))

cap_cards = "\n".join(
    f'''<article class="cap">
      <span class="eyebrow">Capstone · {cap_by_slug[slug]["board"]}</span>
      <h3>{html.escape(title)}</h3>
      <p>{html.escape(desc)}</p>
      <a href="{R(cap_by_slug[slug]['path'] + '/README.md')}">Open project & wiring →</a>
    </article>''' for slug, title, desc in CAPSTONES)

compact = [{"i": m["index"], "t": m["title"], "s": m["stage"], "d": m["day"], "l": m["slug"],
            "b": m["board"], "r": m["difficulty"], "p": m["path"], "c": m["concepts"][:4]} for m in manifest]

page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Arduino Zero to Hero — Adnan's Physical Computing Portfolio</title>
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%230b172a'/%3E%3Cpath d='M36 8L16 36h14l-4 20 22-30H34z' fill='%234fd1c5'/%3E%3C/svg%3E">
<meta name="description" content="71 deduplicated, bug-fixed Arduino projects arranged as a six-stage A-to-Z electronics curriculum with per-project hardware wiring guides.">
<style>
:root{{--ink:#0f172a;--muted:#526179;--bg:#f7f9fc;--card:#fff;--line:#dfe6f0;--accent:#0d6e6e;--accent2:#1d4ed8;--dark:#0b172a;}}
*{{box-sizing:border-box}}
html{{scroll-behavior:smooth}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}}
a{{color:var(--accent2);text-decoration:none}} a:hover{{text-decoration:underline}}
header{{background:var(--dark);color:#e8eef8;padding:18px 0;position:sticky;top:0;z-index:10;border-bottom:1px solid #1e3152}}
.wrap{{max-width:1160px;margin:0 auto;padding:0 24px}}
nav{{display:flex;align-items:center;justify-content:space-between;gap:20px;flex-wrap:wrap}}
.brand{{font-weight:800;letter-spacing:-.02em;color:#fff;font-size:1.05rem}}
.brand span{{color:#4fd1c5}}
nav .links{{display:flex;gap:20px;flex-wrap:wrap;font-size:.92rem}}
nav a{{color:#c9d6ea}} nav a:hover{{color:#fff;text-decoration:none}}
.hero{{background:linear-gradient(135deg,#0b172a 0%,#12324a 60%,#0d6e6e 100%);color:#fff;padding:76px 0 70px}}
.hero .eyebrow{{font:600 .78rem/1 ui-monospace,SFMono-Regular,Menlo,monospace;letter-spacing:.16em;text-transform:uppercase;color:#6ee7d7}}
.hero h1{{font-size:clamp(2.3rem,5.5vw,3.9rem);line-height:1.08;letter-spacing:-.035em;margin:16px 0 18px;max-width:880px}}
.hero p{{font-size:1.12rem;max-width:760px;color:#d3e0f0;margin:0 0 28px}}
.buttons{{display:flex;gap:12px;flex-wrap:wrap}}
.btn{{display:inline-block;padding:11px 20px;border-radius:8px;font-weight:600;font-size:.94rem}}
.btn.primary{{background:#4fd1c5;color:#062226}} .btn.primary:hover{{background:#7ce3d9;text-decoration:none}}
.btn.ghost{{border:1px solid #6c88ad;color:#eaf2ff}} .btn.ghost:hover{{background:#1c3454;text-decoration:none}}
.cmd{{background:var(--dark);color:#e2e8f0;border-radius:12px;padding:18px 20px;overflow-x:auto;
 font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.86rem;line-height:1.7;margin:0 0 18px}}
.stats{{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:16px;margin-top:48px}}
.stat{{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);border-radius:12px;padding:18px 20px}}
.stat b{{display:block;font-size:2rem;line-height:1.1;letter-spacing:-.02em}}
.stat span{{color:#b5c7df;font-size:.86rem}}
section{{padding:64px 0}} section.alt{{background:#eef3f9;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}}
h2{{font-size:clamp(1.6rem,3vw,2.25rem);letter-spacing:-.025em;margin:0 0 10px}}
.lead{{color:var(--muted);max-width:780px;margin:0 0 32px}}
.eyebrow{{font:700 .74rem/1 ui-monospace,SFMono-Regular,Menlo,monospace;letter-spacing:.14em;text-transform:uppercase;color:var(--accent)}}
.grid3{{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:18px}}
.card,.stage,.cap{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:22px}}
.card h3,.stage h3,.cap h3{{margin:8px 0 8px;font-size:1.12rem}}
.card p,.stage p,.cap p{{margin:0 0 14px;color:var(--muted);font-size:.94rem}}
.stage-top{{display:flex;justify-content:space-between;align-items:center;gap:10px}}
.stage-no{{font:800 .85rem ui-monospace,monospace;color:var(--accent);background:#e2f5f3;padding:4px 9px;border-radius:6px}}
.diff{{font-size:.78rem;color:var(--muted)}}
.stage-link,.cap a{{font-weight:650;font-size:.9rem}}
.controls{{display:flex;gap:12px;flex-wrap:wrap;align-items:center;margin:0 0 22px}}
.chips{{display:flex;gap:8px;flex-wrap:wrap}}
.chip{{border:1px solid var(--line);background:#fff;color:var(--ink);border-radius:999px;padding:7px 14px;font-size:.85rem;cursor:pointer;font-weight:600}}
.chip.active{{background:var(--accent);border-color:var(--accent);color:#fff}}
#q{{flex:1;min-width:220px;padding:10px 14px;border:1px solid var(--line);border-radius:8px;font:inherit;background:#fff}}
.projects{{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:14px}}
.proj{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:16px 18px;display:flex;flex-direction:column;gap:8px}}
.proj .meta{{display:flex;justify-content:space-between;gap:8px;font:600 .74rem ui-monospace,monospace;color:var(--muted)}}
.proj h4{{margin:0;font-size:.99rem;line-height:1.3}}
.proj .tags{{display:flex;flex-wrap:wrap;gap:5px}}
.tag{{font-size:.72rem;background:#eef3f9;color:#334a66;padding:2px 7px;border-radius:5px}}
.proj a{{font-size:.84rem;font-weight:650;margin-top:auto}}
footer{{background:var(--dark);color:#aebfd6;padding:40px 0;font-size:.9rem}}
footer a{{color:#6ee7d7}} .foot-links{{display:flex;gap:18px;flex-wrap:wrap;margin-top:12px}}
.note{{border-left:3px solid var(--accent);background:#e7f4f3;padding:14px 18px;border-radius:0 8px 8px 0;color:#16424a;font-size:.94rem}}
</style>
</head>
<body>
<header><div class="wrap"><nav>
  <div class="brand">Arduino <span>Zero to Hero</span></div>
  <div class="links">
    <a href="#overview">Overview</a><a href="#curriculum">Roadmap</a><a href="#projects">Projects</a>
    <a href="#capstones">Capstones</a><a href="#community">Community</a><a href="{R('README.md')}">Repository</a>
  </div>
</nav></div></header>

<div class="hero"><div class="wrap">
  <div class="eyebrow">Adnan · Port Said, Egypt</div>
  <h1>Seventy-one Arduino projects, from a blinking LED to a camera stream.</h1>
  <p>This is my learning archive, rebuilt so somebody else can use it: duplicate folders removed,
  bugs fixed, and every circuit drawn from the same netlist that the sketch uses. You can press
  the circuits here; the documentation is generated from the code, so it does not go stale.</p>
  <div class="buttons">
    <a class="btn primary" href="sketches/01-digital-io/day-1-traffic-buttons/">Try a circuit</a>
    <a class="btn ghost" href="schematics.html">All schematics</a>
    <a class="btn ghost" href="{R('ROADMAP.md')}">Build order</a>
    <a class="btn ghost" href="{R('REVIEW.md')}">Engineering notes</a>
  </div>
  <div class="stats">
    <div class="stat"><b>71</b><span>sketches, cleaned up and commented</span></div>
    <div class="stat"><b>6</b><span>stages, difficulty 1 to 5</span></div>
    <div class="stat"><b>3</b><span>boards: UNO, UNO R4 WiFi, ESP32-CAM</span></div>
    <div class="stat"><b>71</b><span>interactive pages, one per project</span></div>
    <div class="stat"><b>10</b><span>QA rule families, run on every push</span></div>
  </div>
</div></div>

<section id="overview"><div class="wrap">
  <div class="eyebrow">What is here</div>
  <h2>Four things, each with a reason to exist</h2>
  <p class="lead">The sketches are the point. Everything else is there so that a reader can
  wire one up without guessing, see the circuit before building it, and check that the
  documentation still matches the code.</p>
  <div class="grid3">
    <div class="card"><h3>The sketches</h3><p>71 projects in six stages: LEDs and buttons first, then PWM and serial, motors and sensors, displays, graphics, and finally WiFi, touch and an ESP32-CAM server. Each folder holds the sketch, a README with the pin map and hookup steps, and the netlist its drawings come from.</p><a href="#projects">Browse the index →</a></div>
    <div class="card"><h3>The circuits</h3><p>Every project has a page at its own address. The drawing is interactive: press a button and the circuit closes, the parts that sketch drives light up, the wire carries a current. Hover a net to trace it, drag a part to move it.</p><a href="sketches/01-digital-io/day-1-traffic-buttons/">Open Day 1 →</a> · <a href="schematics.html">all 71 sheets →</a></div>
    <div class="card"><h3>The checks</h3><p>A script reads every project and fails the build when the pin table, the sketch and the manifest disagree, when a credential was committed, or when a generated file has drifted from its source. The rules are listed in <code>tools/README.md</code>; the reasoning is in <a href="{R('DECISIONS.md')}">DECISIONS.md</a>.</p><a href="#checks">How to run them →</a></div>
    <div class="card"><h3>The teaching material</h3><p>A build order with the concepts each project introduces, a parts list by stage, a wiring and safety guide, and a six-session workshop plan written for running this with other people.</p><a href="{R('OUTCOMES.md')}">Learning outcomes →</a></div>
  </div>
</div></section>

<section id="checks" class="alt"><div class="wrap">
  <div class="eyebrow">Reproducibility</div>
  <h2>Check it in a minute</h2>
  <p class="lead">No claim on this site depends on trusting me. Three commands reproduce the
  checks that CI runs on every push, and a fourth shows what was removed from the original folder.</p>
  <pre class="cmd">python -m pytest tests -q
python tools/qa.py --strict
python tools/build_interactive.py --check
python tools/render_schematics.py --check</pre>
  <p class="lead">The deduplication was done with hashes rather than by eye:
  {SRC_STAT} files audited against a byte-identical mirror, {RED_STAT} redundant copies
  removed. What was compared, and what was kept, is in
  <a href="{R('REPLICATION_AUDIT.md')}">REPLICATION_AUDIT.md</a>.</p>
</div></section>

<section id="curriculum" class="alt"><div class="wrap">
  <div class="eyebrow">A-to-Z progression</div>
  <h2>Six stages, measurable difficulty</h2>
  <p class="lead">Ordered by what each project teaches, not by the original Day numbers (which revisited earlier topics). Start with LEDs and buttons; end with WiFi, touch and a live camera server.</p>
  <div class="grid3">{stage_cards}</div>
</div></section>

<section id="projects"><div class="wrap">
  <div class="eyebrow">Full index</div>
  <h2>All 71 projects</h2>
  <p class="lead">Filter by stage or search by concept, component or board. Every card opens its interactive circuit, its README and its polished sketch.</p>
  <div class="controls">
    <div class="chips" id="chips"></div>
    <input id="q" type="search" placeholder="Search title, board, concept (e.g. servo, OLED, UDP)…" aria-label="Search projects">
  </div>
  <div class="projects" id="list"></div>
</div></section>

<section id="capstones" class="alt"><div class="wrap">
  <div class="eyebrow">Portfolio highlight reel</div>
  <h2>Five capstone builds</h2>
  <p class="lead">These five demonstrate the widest range of skills: sensors, serial protocols, state machines, graphics, physics, UI and networking.</p>
  <div class="grid3">{cap_cards}</div>
</div></section>

<section id="community"><div class="wrap">
  <div class="eyebrow">Open educational resource</div>
  <h2>Made to be taught and reused</h2>
  <p class="lead">Every sketch is MIT-licensed original work with no vendored third-party libraries, no real credentials and reproducible generator tooling. A six-session workshop plan, parts budget and safety checklist are included so youth initiatives and classrooms can adopt it directly.</p>
  <div class="note">Safety by design: external power for motors, servos and LED strips; common-ground rules; input pull-up guidance; and `secrets.example.h` templates so WiFi passwords never enter version control.</div>
  <div class="buttons" style="margin-top:20px">
    <a class="btn ghost" href="{R('COMMUNITY_IMPACT.md')}">Workshop & community guide</a>
    <a class="btn ghost" href="{R('CONTRIBUTING.md')}">Contributing</a>
    <a class="btn ghost" href="{R('CITATION.cff')}">Cite this repository</a>
  </div>
</div></section>

<footer><div class="wrap">
  <div><strong>Arduino Zero to Hero</strong> · by Adnan · Port Said, Egypt · MIT License</div>
  <div class="foot-links">
    <a href="{R('README.md')}">README</a><a href="{R('OUTCOMES.md')}">Outcomes</a><a href="{R('ROADMAP.md')}">Roadmap</a>
    <a href="{R('REPLICATION_AUDIT.md')}">Replication audit</a><a href="{R('PRESENTATION.md')}">Presentation kit</a>
    <a href="{R('SHOWCASE.md')}">Capstone showcase</a><a href="{R('LIBRARIES.md')}">Libraries</a><a href="{R('NOTICE.md')}">Notice</a>
  </div>
</div></footer>

<script>
const REPO = "{REPO}";
const DATA = {json.dumps(compact, ensure_ascii=False, separators=(",", ":"))};
const STAGE_NAMES = {json.dumps({sid: title for sid, title, *_ in STAGES}, ensure_ascii=False)};
const chips = document.getElementById('chips');
const list = document.getElementById('list');
const q = document.getElementById('q');
let active = 'all';
function chip(label, key){{
  const b = document.createElement('button');
  b.className = 'chip' + (active === key ? ' active' : '');
  b.textContent = label;
  b.onclick = () => {{ active = key; render(); }};
  chips.appendChild(b);
}}
function render(){{
  [...chips.children].forEach((c,i) => c.classList.toggle('active', (i===0 ? 'all' : Object.keys(STAGE_NAMES)[i-1]) === active));
  const needle = q.value.trim().toLowerCase();
  const items = DATA.filter(d =>
    (active === 'all' || d.s === active) &&
    (!needle || (d.t + ' ' + d.b + ' ' + d.d + ' ' + d.c.join(' ')).toLowerCase().includes(needle))
  );
  list.innerHTML = items.map(d => `<article class="proj">
    <div class="meta"><span>#${{String(d.i).padStart(2,'0')}} · ${{STAGE_NAMES[d.s].split('—')[0].trim()}}</span><span>Difficulty ${{d.r}}/5</span></div>
    <h4>${{d.t}}</h4>
    <div class="tags">${{d.c.map(c => `<span class="tag">${{c}}</span>`).join('')}}</div>
    <div class="meta"><span>${{d.d}}</span><span>${{d.b}}</span></div>
    <a href="sketches/${{d.s}}/${{d.l}}/"><strong>Interactive circuit →</strong></a>
    <a href="${{REPO}}/blob/main/${{d.p}}/README.md">Wiring &amp; explanation →</a>
  </article>`).join('') || '<p>No projects match that search.</p>';
}}
chip('All 71', 'all');
Object.entries(STAGE_NAMES).forEach(([k,v]) => chip(v.split('—')[0].trim(), k));
q.addEventListener('input', render);
render();
</script>
</body>
</html>
'''

DOCS = os.path.join(ROOT, "docs")


def render():
    """Return the self-contained site as a string (no disk access)."""
    return page


def main(argv=None):
    check = bool(argv and "--check" in argv)
    path = os.path.join(DOCS, "index.html")
    if check:
        current = open(path, encoding="utf-8").read() if os.path.isfile(path) else ""
        if current != page:
            print("SITE OUT OF DATE: docs/index.html")
            print("Run: python tools/build_site.py")
            return 1
        print(f"site OK: docs/index.html matches manifest.json ({len(page)} chars)")
        return 0
    os.makedirs(DOCS, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(page)
    with open(os.path.join(DOCS, ".nojekyll"), "w", encoding="utf-8", newline="\n") as f:
        f.write("")
    print("Wrote docs/index.html (", len(page), "bytes )")
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main(sys.argv[1:]))
