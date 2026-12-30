# Capstone Showcase — Five Systems, One Skill Ladder

Each capstone below is a real, polished sketch from this repository with an exact line count, hardware wiring README and a documented role in the curriculum. They were chosen to show breadth: sensing, real-time serial protocols, control algorithms, graphics, physics and networking.

---

## 1. Sweeping Ultrasonic Radar + Processing Plot
`sketches/04-displays-comm/day-23-radar-processing` · **98 lines** · Arduino UNO

```mermaid
flowchart LR
  S[Servo sweep 15°→165°] --> U[HC-SR04 Trig/Echo]
  U --> C[distance = duration * 0.034 / 2]
  C --> A[< 20 cm: LED + 1 kHz tone]
  C --> P["Serial: angle,distance."]
  P --> V[Processing radar canvas]
```

- **Hardware:** HC-SR04 on pins 10/11, servo on 12, passive buzzer on 7, LED on 8, external 5 V servo supply.
- **Engineering demonstrated:** time-of-flight measurement, mechanical scanning, threshold actuation, a delimiter-terminated CSV protocol (`angle,distance.`) consumed by two Processing visualizers in `visualizers/`.
- **Why it stands out:** the desktop plot is driven entirely by the microcontroller's serial stream — the same pattern used in real radar and telemetry tools.

## 2. Barometric Altimeter with Exponential Smoothing
`sketches/04-displays-comm/day-37-barometric-altimeter` · **145 lines** · Arduino UNO

```mermaid
flowchart LR
  B[BMP085 I2C pressure] --> R[Button sets P0 base]
  B --> F["h = (T0/L)·(1 − (P/P0)^(R·L/(M·g)))"]
  F --> E["Height = 0.95·Height + 0.05·HeightNow"]
  E --> O[SSD1306 OLED: Now / Avg / Base hPa]
```

- **Hardware:** BMP085/BMP180 + 128×64 SSD1306 sharing the I2C bus, base-calibration button on pin 3.
- **Engineering demonstrated:** I2C device coexistence (0x77 + 0x3C), physical barometric modelling, unit conversion (Pa → hPa, m → ft), and a first-order low-pass filter that suppresses sensor jitter.
- **Why it stands out:** it turns noisy raw pressure into a usable relative-altitude instrument with a calibration step, not just a sensor readout.

## 3. Five-Level AI Ping Pong with OLED HUD
`sketches/05-matrix-games/day-28-1-ai-ping-pong-oled` · **615 lines** · Arduino UNO R4 WiFi

```mermaid
flowchart TD
  IN[4 INPUT_PULLUP buttons + millis() debounce] --> SM{Game state machine}
  SM -->|start| CD[3-2-1 countdown + tones]
  SM -->|playing| PHY[Ball + 2 paddles on frame 8×12]
  PHY --> AI[AI paddle: probability scales with level]
  PHY --> FX[Zigzag / speed boost after score > 6]
  SM --> HUD[SSD1306 score, level, effects, YES/NO prompts]
  HUD -.->|OLED absent| F[Graceful fallback: matrix + error beep]
```

- **Hardware:** UNO R4 WiFi on-board 8×12 matrix, optional SSD1306 OLED on SDA/SCL, 4 buttons (8, 7, 5, 4), passive buzzer on 6.
- **Engineering demonstrated:** finite state machine (start, countdown, play, pause, restart prompt, next-level prompt, victory), `millis()` debouncing instead of blocking `delay`, probabilistic AI difficulty across 5 levels, random-seeded variety, and graceful degradation when the optional display is missing.
- **Why it stands out:** at 615 lines it is the largest original program in the collection and behaves like a complete embedded product, not a toy loop.

## 4. Asteroid Impact Simulator
`sketches/06-iot-capstones/hackathon-asteroid-impact-sim` · **161 lines** · Arduino UNO

```mermaid
flowchart LR
  P1[Size pot A0] --> SR[smoothRead: 10-sample average]
  P2[Velocity pot A1] --> SR
  SR --> E["energy = size × velocity × 5"]
  E --> I["intensity = (energy / 600000)^0.7"]
  I --> L[16× WS2812 green→yellow→red]
  I --> O[OLED: size, velocity, energy, intensity, severity]
  I --> B[Buzzer: land 600/900 Hz, ocean 1000/1500 Hz]
```

- **Hardware:** dual potentiometers, 16-pixel WS2812 strip on pin 6 (external 5 V, 330 Ω + 1000 µF), SSD1306 OLED, passive buzzer, mode button.
- **Engineering demonstrated:** weighted moving-average input smoothing, a physical energy model, gamma-curved colour/brightness mapping, multi-output UI (LED + OLED + audio), and a land/ocean state toggle.
- **Why it stands out:** a coherent multi-sensory simulation built from low-cost parts — the kind of exhibit that works in a public workshop.

## 5. ESP32-CAM Web Streamer
`sketches/06-iot-capstones/esp32-cam-web-server` · **149 lines** · AI-Thinker ESP32-CAM

```mermaid
flowchart LR
  C[OV2640/OV3660 camera] --> CFG{camera_config_t}
  CFG -->|PSRAM found| UX[UXGA, 2 frame buffers, JPEG Q10]
  CFG -->|no PSRAM| SV[SVGA, DRAM buffer]
  UX --> W[WiFiS3 / WiFi.begin SSID,PASS]
  SV --> W
  W --> H[app_httpd.cpp: HTTP + MJPEG stream]
```

- **Hardware:** AI-Thinker ESP32-CAM, FTDI 3.3 V USB-TTL for flashing, separate 5 V ≥ 2 A supply.
- **Engineering demonstrated:** hardware capability detection (`psramFound()`), camera register tuning by sensor ID, frame-buffer placement, HTTP/MJPEG server task model, partition scheme configuration, and credential removal from source.
- **Why it stands out:** the bridge from bare-metal GPIO into a network-connected embedded device, with the security fix applied in the code itself.

---

## How the five connect

| System | Input | Processing | Output | Core skill |
|---|---|---|---|---|
| Radar | Ultrasonic + servo angle | Time-of-flight + threshold | LED, tone, CSV → Processing | Sensing & telemetry |
| Altimeter | I2C pressure | Barometric formula + filter | OLED instrument | Physics & signal smoothing |
| AI Ping Pong | 4 buttons + optional OLED | State machine + AI + collision | 8×12 matrix + audio | Embedded software architecture |
| Asteroid Sim | 2 analogue pots + button | Energy model + gamma curve | WS2812 + OLED + buzzer | Multi-output UI |
| Camera Server | Camera sensor + WiFi | PSRAM-aware configuration | HTTP/MJPEG stream | Networked embedded systems |

Full wiring and step-by-step build instructions for each are in the `README.md` inside its sketch folder.
