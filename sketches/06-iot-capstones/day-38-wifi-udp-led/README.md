# 63. WiFi UDP Single-Intensity RGB LED

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 6 — IoT, Touch & Capstone Projects
> Original source: `Day_38_WiFi_LED/Day_38_WiFi_LED.ino` · Day 38 · Difficulty **4/5**

## What it does

Joins WiFi, opens a UDP server on port 12345 and sets all three RGB channels to a brightness received as a text number (0–255).

## What you learn

WiFiS3, WiFiUDP, UDP server, packet parsing, secrets.h hygiene

## Hardware required

- Arduino UNO R4 WiFi
- Common-cathode RGB LED, 3 × 220 Ω resistors

## Libraries

`WiFiS3 (built-in on R4 WiFi)`
Headers in code: `WiFiS3.h`, `secrets.h`

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `9` | RGB red anode (via 220 Ω) | Common cathode to GND |
| `10` | RGB green anode (via 220 Ω) | Common cathode to GND |
| `11` | RGB blue anode (via 220 Ω) | Common cathode to GND |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/06-iot-capstones/day-38-wifi-udp-led/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-38-wifi-udp-led).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Common-cathode RGB LED: cathode to GND; red anode via 220 Ω to pin 9, green to 10, blue to 11.
2. Copy `secrets.example.h` → `secrets.h` and enter your WiFi SSID/password (`SSID`, `PASS`), then upload.
3. Read the board's local IP at 9600 baud and send a UDP string like `180` to port 12345; all three channels dim to 180/255.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-38-wifi-udp-led.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO R4 WiFi** and the correct COM/port.
3. Copy `secrets.example.h` → `secrets.h` and fill in your own WiFi credentials. **Never commit real credentials.**
4. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — prints connection progress, local IP and the UDP port.

**Expected result:** Send a UDP packet to the printed IP on port **12345** from any UDP client (e.g. `nc -u <IP> 12345` or a Python socket). The board replies to the sender.

## Polishing notes (changes from the original sketch)

- Fixed invalid `int(myPacket)` (cannot cast a `char*` to `int`) and `colorIntensity.trim()` (called on an `int`) — replaced with `atoi()` + `constrain()`.
- Bounded the UDP buffer read to 254 bytes to prevent a 1-byte overflow when writing the null terminator.
- Switched `digitalWrite()` to `analogWrite()` for dimming and populated `response` (the original replied with an empty string).
- Real WiFi credentials removed from the repository; `secrets.example.h` provided instead.

## Additional files in this folder

- `secrets.example.h` — Template for your WiFi credentials — copy to `secrets.h` (git-ignored).
