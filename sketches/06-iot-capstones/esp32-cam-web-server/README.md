# 69. ESP32-CAM WiFi Camera Web Server

> Part of [Arduino Zero to Hero](../../../README.md) — Stage 6 — IoT, Touch & Capstone Projects
> Original source: `ESP32_CAM/ESP32_CAM.ino` · ESP32-CAM module · Difficulty **5/5**

## What it does

Boots an OV2640/OV3660 camera, auto-detects PSRAM to choose UXGA/SVGA buffers, joins WiFi and serves a live MJPEG stream over HTTP.

## What you learn

esp_camera, PSRAM detection, OV2640/OV3660 tuning, camera web server, WiFi credentials hygiene

## Hardware required

- AI-Thinker ESP32-CAM
- On-board OV2640/OV3660 camera
- FTDI USB-TTL adapter (3.3 V TX/RX)
- External 5 V 2 A supply

## Libraries

`esp_camera, esp_http_server (ESP32 Arduino core — ESP32 boards package ≥ 2.0)`
Headers in code: `esp_camera.h`, `WiFi.h`, `board_config.h`, `secrets.h`

Install missing libraries with **Tools → Manage Libraries…** (see [LIBRARIES.md](../../../LIBRARIES.md)).

## Pin map & wiring

| Board pin | Component / signal | Connect to |
|---|---|---|
| `GPIO 0` | Download mode | Hold LOW to GND while resetting to flash; leave unconnected for normal run |
| `U0R / U0T` | FTDI RX / TX | FTDI TX → U0R, FTDI RX → U0T; use 3.3 V logic |
| `5 V / GND` | Power | External 5 V ≥ 2 A; do NOT power from FTDI 3.3 V |

**[Open this circuit — interactive](https://qabellox.github.io/arduino-zero-to-hero/sketches/06-iot-capstones/esp32-cam-web-server/)** · press the buttons, trace a net, drag parts around. [All 71 sheets on one page](https://qabellox.github.io/arduino-zero-to-hero/schematics.html#esp32-cam-web-server).

> Files in this folder: [`wiring.svg`](wiring.svg) (vector source) · [`wiring.png`](wiring.png) (raster preview) · [`wiring.json`](wiring.json) (netlist, usable in Wokwi, Tinkercad Circuits or Fritzing — see [WIRING_GUIDE.md](../../../WIRING_GUIDE.md)).

### Step-by-step hookup

1. Select **Tools → Board → ESP32 Arduino → AI-Thinker ESP32-CAM**, partition scheme 'Huge APP (3MB No OTA)' and enable PSRAM if your module has it.
2. For flashing: wire FTDI TX → U0R, RX → U0T, GND → GND; hold GPIO0 to GND while pressing RST, then release GPIO0 after upload starts.
3. Copy `secrets.example.h` → `secrets.h` and set `SSID` / `PASS`; power the camera from a separate 5 V 2 A supply (the camera draws >500 mA during capture).
4. Open the printed `http://<IP>` URL in a browser to view and configure the stream.

> **Safety:** power motors, WS2812 strips and high-current loads from an external supply sized for the load, never from an Arduino I/O pin. Tie all grounds together (Arduino GND ↔ external supply GND). Double-check polarity before powering.

## Upload & run

1. Open `esp32-cam-web-server.ino` in Arduino IDE (or `arduino-cli`).
2. Select **Tools → Board → AI-Thinker ESP32-CAM** and the correct COM/port.
3. Copy `secrets.example.h` → `secrets.h` and fill in your own WiFi credentials. **Never commit real credentials.**
4. Compile and upload, then open Serial Monitor.

**Serial Monitor:** 115200 baud — prints WiFi connection progress and the camera stream URL.

**Expected result:** 'Camera Ready! Use http://<IP> to connect' — open the URL for live video and face-detection settings.

## Polishing notes (changes from the original sketch)

- Removed the hardcoded WiFi SSID and password from the original sketch and replaced them with `#include "secrets.h"` + `secrets.example.h`.
- Kept the required Espressif camera-server support files together in this sketch folder and documented the exact board/partition/PSRAM settings, FTDI wiring and GPIO0 flashing procedure.
- Documented that `pinMode(13/14, INPUT_PULLUP)` in the sketch is inside `#if defined(CAMERA_MODEL_ESP_EYE)` — those two pins apply only to the ESP-EYE camera model, not the AI-Thinker ESP32-CAM in the pin table.

## Additional files in this folder

- `board_config.h` — Camera model pin map (select CAMERA_MODEL_AI_THINKER etc.).
- `camera_pins.h` — GPIO definitions for all supported camera modules.
- `camera_index.h` — Embedded HTML page for the camera web server.
- `app_httpd.cpp` — ESP-IDF HTTP/MJPEG stream and face-detection handlers.
- `partitions.csv` — Custom partition table required by the camera web server.
- `secrets.example.h` — Template for your WiFi credentials — copy to `secrets.h` (git-ignored).
