# 65. WiFi UDP RGB LED — Cleaned-Up Revision

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 6 — IoT, Touch & Capstone Projects
> Original source: `Day_40_WIFI_RGB_LED_Improved/Day_40_WIFI_RGB_LED_Improved.ino` · Day 40 · Difficulty **4/5**

## What it does

A cleaner `r,g,b` UDP parser on pins 8/9/10 that trims whitespace, validates comma positions, clamps channel values and replies with the applied colour.

## What you learn

WiFiS3, WiFiUDP, String parsing, indexOf / substring, input validation

## Hardware required

- Arduino UNO R4 WiFi
- Arduino UNO R4 WiFi, common-cathode RGB LED, 3 × 220 Ω resistors

## Libraries

`WiFiS3 (built-in on R4 WiFi)`

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `8` | RGB red anode (via 220 Ω) | Common cathode to GND |
| `9` | RGB green anode (via 220 Ω) | Common cathode to GND |
| `10` | RGB blue anode (via 220 Ω) | Common cathode to GND |

### Step-by-step hookup

1. RGB LED common cathode → GND; red anode via 220 Ω → pin 8, green → 9, blue → 10.
2. Copy `secrets.example.h` → `secrets.h`, fill in credentials, upload, and read the IP at 9600 baud.
3. Send UDP `255,128,0` on port 12345; malformed packets are ignored.

> **Safety:** power motors, WS2812 strips and high-current loads from an external supply sized for the load, never from an Arduino I/O pin. Tie all grounds together (Arduino GND ↔ external supply GND). Double-check polarity before powering.

## Upload & run

1. Open `day-40-wifi-udp-rgb-clean.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → Arduino UNO R4 WiFi** and the correct COM/port.
3. If `secrets.h` is present, copy `secrets.example.h` → `secrets.h` and fill in your own WiFi credentials. **Never commit real credentials.**
4. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 9600 baud — prints connection info, packet length, payload and applied colour.

Send a UDP packet to the printed IP on port **12345** from any UDP client (e.g. `nc -u <IP> 12345` or a Python socket). The board replies to the sender. A valid packet replies `RGB: R,G,B`.

## Polishing notes (changes from the original sketch)

- Bounded the packet read and null termination to 254 bytes.
- Added comma validation (`firstComma < 0 || secondComma < 0`) and clamped R/G/B to 0–255 before `analogWrite()`.
- Populated `response` — the original sent an empty UDP reply.
- Removed noisy duplicate `Serial.println(myPacket)` calls and real WiFi credentials.

## Additional files in this folder

- `secrets.example.h` — Template for your WiFi credentials — copy to `secrets.h` (git-ignored).
