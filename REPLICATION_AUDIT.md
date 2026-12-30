# Replication Audit — Which Files Are Originals and Which Are Replicas

## 1. Source locations investigated

| Label | Path | Role |
|---|---|---|
| **A (canonical source)** | `D:\Esp32\Arduino` | Primary sketchbook used to build this repo |
| **B (full mirror)** | `D:\flash memory\Arduino` | Exact replica of A |
| Nearby replica C | `D:\flash memory\Adruino_Python\Arduino IDE\` | Contains `Day_38_WiFi_LED` + `Day_39_WIFI_RGB_LED` (WiFi lessons) |
| Nearby replica D | `D:\flash memory\Libraries\Arduino\` | 42 files, separate partial library copy |
| Nearby script copy E | `D:\Arduino_Python` vs `D:\flash memory\Adruino_Python` | Python files (`Grades.py`, `import socket.py`) also duplicated |

## 2. A ↔ B: exact mirror proof

- **2,717 files** in A and **2,717 files** in B.
- **0** path-only differences, **0** size differences, **0** SHA-256 content differences.
- **Verdict:** `D:\flash memory\Arduino` is a complete byte-for-byte replica of `D:\Esp32\Arduino`, not a separate body of work. Nothing in this repo was copied twice from A and B.

## 3. Duplicates *inside* A

| Measure | Value |
|---|---|
| Total files | 2,717 |
| Unique SHA-256 hashes | 2,512 |
| Duplicate clusters | 135 |
| Redundant copies | 205 files / 2,278,102 bytes (~2.2 MB) |

Where those redundant copies come from:

1. **Nested `Arduino/` sketchbook replica (129 files, 1.9 MB)** — contains 10 copied lessons (Days 22, 23, 24.1, 24, 25, 26, 27, 28.1, 28, 29), a duplicated `DHT_sensor_library-1.4.6` and a second `libraries/` tree.
   - **8 of the 10 lessons are byte-identical** to the top-level `Day_*` folders → dropped.
   - `Day_25_LED_Matrix` differs (different scrolling text + heart frame) → archived in [`variants/day25-pharmacy-scrolling-variant.ino`](variants/day25-pharmacy-scrolling-variant.ino).
   - `Day_28.1_AI_Ping_Pong` differs only by two blank lines (14,597 vs 14,594 bytes) → archived in [`variants/day28-ai-ping-pong-whitespace-variant.ino`](variants/day28-ai-ping-pong-whitespace-variant.ino).
2. **`libraries/` (2,505 files, 49,091,085 bytes, 23 library folders)** — third-party libraries with their own examples, `.html` docs, `.png` images, `.md5` checksums and `.map` files. **141 `.ino` examples** live here; they are third-party sample code, not the learner's work, and are excluded from the portfolio (install via Library Manager instead — see [LIBRARIES.md](LIBRARIES.md)).
3. Extra duplicate `.ino`/`.h` pairs among library versions (e.g. `Adafruit_SSD1306` vs `Adafruit_SSD1306_EMULATOR`) account for the remaining clusters.

## 4. Classification of all 222 `.ino` files in A

| Category | Count | Disposition |
|---|---|---|
| Original user sketches (top-level `Day_*`, standalone, hackathons, ESP32-CAM) | **71** | **Canonical → polished into `sketches/`** |
| Nested `Arduino/` lesson copies | 10 | 8 exact duplicates dropped; 2 variants archived in `variants/` |
| Third-party library examples | 141 | Excluded (documented in `LIBRARIES.md`) |
| **Total** | **222** | |

Plus **2 Processing `.pde` sketches** (`Radar_Processing_Visual`, `Visual Radar`) — desktop companions to `Day_23_Radar` / `Hackathon-2`, preserved in [`visualizers/`](visualizers/).

## 5. Credentials found & sanitized

| Original file | Issue | Action |
|---|---|---|
| `Day_38_WiFi_LED/secrets.h`, `Day_39_WIFI_RGB_LED/secrets.h`, `Day_40_WIFI_RGB_LED_Improved/secrets.h` | Contain real `SSID` / `PASS` | Replaced by `secrets.example.h` in each sketch folder; `secrets.h` git-ignored |
| `ESP32_CAM/ESP32_CAM.ino` | Hardcoded `ssid` / `password` literals | Replaced by `#include "secrets.h"` + `secrets.example.h` |
| 5 `secrets.h` inside `libraries/` examples | Third-party example placeholders | Not copied into this repo |

**No real WiFi SSID or password appears anywhere in this repository.**

## 6. Reproducibility

The catalog and generator scripts live in `tools/` (run `python tools/build_repo.py` with `ARDUINO_SOURCE` pointing at the sketchbook root). They assert that the 71 catalog entries match the exact set of canonical original `.ino` files, apply the documented fixes only when the exact original text is present, and fail loudly if a fix target changes.
