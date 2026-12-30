# 64. WiFi UDP Full RGB LED (r,g,b)

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 6 — IoT, Touch & Capstone Projects
> Original source: `Day_39_WIFI_RGB_LED/Day_39_WIFI_RGB_LED.ino` · Day 39 · Difficulty **4/5**

## What it does

Receives UDP packets in either `r,g,b` format (e.g. `255,80,0`) or a single intensity value, and drives the RGB LED accordingly.

## What you learn

WiFiS3, WiFiUDP, CSV packet parsing, constrain(), dual-mode fallback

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

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/06-iot-capstones/day-39-wifi-udp-rgb/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#day-39-wifi-udp-rgb).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Same RGB circuit as Day 38 (pins 9/10/11, common cathode to GND).
2. Copy `secrets.example.h` → `secrets.h`, fill in WiFi credentials, upload, and note the IP at 9600 baud.
3. Send `255,0,128` (RGB) or `100` (all channels) to UDP port 12345.

> **Safety:** check LED polarity and resistor values before powering the circuit.

## Upload & run

1. Open `day-39-wifi-udp-rgb.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO R4 WiFi** and the correct COM/port.
3. Copy `secrets.example.h` → `secrets.h` and fill in your own WiFi credentials. **Never commit real credentials.**
4. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — prints the received packet and the reply string.

**Expected result:** Send a UDP packet to the printed IP on port **12345** from any UDP client (e.g. `nc -u <IP> 12345` or a Python socket). The board replies to the sender. For `255,0,128` the board replies `RGB: 255,0,128`.

## Polishing notes (changes from the original sketch)

- Fixed a buffer overflow: `myPacket[dataLen] = 0` used the original `dataLen` even after reading at most 254 bytes (and could write past index 254).
- Documented both packet modes and `constrain(red/green/blue, 0, 255)`.
- Real WiFi credentials removed; `secrets.example.h` provided.

## Additional files in this folder

- `secrets.example.h` — Template for your WiFi credentials — copy to `secrets.h` (git-ignored).
