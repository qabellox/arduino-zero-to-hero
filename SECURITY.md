# Security Policy

This repository is a hardware portfolio and teaching resource. The realistic risk
is not a server compromise — it is **leaking WiFi credentials** or **damaging
hardware**, so the policy covers both.

## Credentials

- No credentials are stored in this repository. Every WiFi sketch that needs them
  includes a local `secrets.h` that is **git-ignored** (`.gitignore`, `**/secrets.h`).
- Each such sketch ships a `secrets.example.h` template:
  `sketches/06-iot-capstones/*/secrets.example.h`.
- Four credential files were found in the original sketchbook and sanitised before
  publication: three `secrets.h` shadow headers plus one hard-coded SSID/password in
  the ESP32-CAM sketch (see [REPLICATION_AUDIT.md](REPLICATION_AUDIT.md)).
- `python tools/qa.py` fails the build if a credential-like string, a committed
  `secrets.h`, or a sketch that includes `secrets.h` without a template appears.

**If you fork this for your own course:** rotate any credentials that were ever
committed to *your* fork. Git history is not cleaned by deleting the file.

## Reporting a vulnerability

Open a **private** security advisory on GitHub
(<https://github.com/qabellox/arduino-zero-to-hero/security/advisories/new>) rather
than a public issue if the report involves a credential, an unsafe wiring pattern
that could damage hardware, or anything exploitable in the ESP32-CAM web server
(e.g. an unauthenticated endpoint that exposes more than the video stream).

Please include:

- the file path and line number,
- the board / component combination affected,
- what an attacker or a builder could do with it,
- a suggested fix if you have one.

Expect an acknowledgement within a few days. This is a personal portfolio project,
so there is no bug bounty — credit in the fix commit instead.

## Hardware safety

The sketches are written for 5 V Arduino boards and a 3.3 V ESP32-CAM. The rules
that keep the hardware alive are in [WIRING_GUIDE.md](WIRING_GUIDE.md); the ones
that matter most:

- Never power a motor, servo, stepper or WS2812 strip from an I/O pin.
- Tie every external supply's GND to the board's GND.
- HC-SR04 Echo is 5 V — level-shift it before a 3.3 V-only input.
- Respect LED polarity and always use a series resistor.

## Supported versions

The repository is documentation and sketches, not a released library: fixes land on
`main`, and there are no maintained release branches.
