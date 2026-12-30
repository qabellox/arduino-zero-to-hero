/*
  ============================================================================
  Arduino Zero to Hero  |  Hackathon — Asteroid Impact Simulator
  Original sketch : Hackathon-Arduino-simulation/Hackathon-Arduino-simulation.ino
  Day / module    : Hackathon
  Stage           : 06-iot-capstones   |   Difficulty: 5/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : multi-sensor UI, smoothRead averaging, map / pow intensity curve, WS2812 colour ramp, OLED dashboard, tone alerts
  Libraries       : Adafruit GFX Library, Adafruit SSD1306, Adafruit NeoPixel
  ----------------------------------------------------------------------------
  Two potentiometers set asteroid size (10–2000 m) and velocity (5–120 km/s); energy drives a green→yellow→red 16-LED strip, buzzer alerts and an OLED impact report.
  Pin map         : SDA: SSD1306 OLED SDA | SCL: SSD1306 OLED SCL | 6: WS2812 strip DIN | 2: Passive buzzer (+) | 3: Land / Ocean toggle button | A0: Size potentiometer wiper | A1: Velocity potentiometer wiper
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
// -------------------- LIBRARIES --------------------
#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include <Adafruit_NeoPixel.h>

// -------------------- OLED --------------------
#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64
#define OLED_RESET -1
Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, OLED_RESET);

// -------------------- WS2812 STRIP --------------------
#define LED_PIN 6
#define LED_COUNT 16
Adafruit_NeoPixel strip(LED_COUNT, LED_PIN, NEO_GRB + NEO_KHZ800);

// -------------------- OTHER COMPONENTS --------------------
#define BUZZER 2
#define BUTTON 3
#define SIZE_POT A0
#define VEL_POT A1

bool impactOnLand = true;

// -------------------- HELPERS --------------------
int smoothRead(int pin) {
  long sum = 0;
  for (int i = 0; i < 10; i++) {
    sum += analogRead(pin);
    delay(2);
  }
  return sum / 10;
}

// -------------------- SETUP --------------------
// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  Serial.begin(9600);
  Serial.println("Starting setup...");

  pinMode(BUTTON, INPUT_PULLUP);
  pinMode(BUZZER, OUTPUT);

  strip.begin();
  strip.show();
  strip.setBrightness(150);

  if (!display.begin(SSD1306_SWITCHCAPVCC, 0x3C)) {
    Serial.println(F("OLED not found at 0x3C. Trying 0x3D..."));
    if (!display.begin(SSD1306_SWITCHCAPVCC, 0x3D)) {
      Serial.println(F("OLED not responding. Check wiring."));
      while (true);
    }
  }

  display.clearDisplay();
  display.setTextSize(1);
  display.setTextColor(SSD1306_WHITE);
  display.setCursor(10, 25);
  display.println("Asteroid Impact Sim");
  display.display();
  delay(1500);

  Serial.println("Setup complete!");
}

// -------------------- MAIN LOOP --------------------
// ---------- loop(): runs forever ----------
void loop() {
  int sizeVal = smoothRead(SIZE_POT);
  int velVal = smoothRead(VEL_POT);

  // Map to more realistic and extended values
  int asteroidSize = map(sizeVal, 0, 1023, 10, 2000);  // up to 2 km
  int velocity = map(velVal, 0, 1023, 5, 120);         // up to 120 km/s

  // Toggle mode
  if (digitalRead(BUTTON) == LOW) {
    impactOnLand = !impactOnLand;
    delay(300);
  }

  // Amplified energy scaling for full LED range
  long energy = (long)asteroidSize * velocity * 5;  // ×5 makes red reachable

  // Normalize 0–100% impact intensity
  float intensity = constrain((float)energy / 600000.0, 0.0, 1.0);
  intensity = pow(intensity, 0.7);  // smoother ramp-up

  // Calculate color (green → yellow → red)
  int r = intensity * 255;
  int g = (1.0 - intensity) * 255;
  int b = 0;

  // Set LED brightness dynamically
  int brightness = map(intensity * 100, 0, 100, 40, 255);
  strip.setBrightness(brightness);

  // Update LED strip
  for (int i = 0; i < LED_COUNT; i++) {
    strip.setPixelColor(i, strip.Color(r, g, b));
  }
  strip.show();

  // Buzzer alert
  if (energy > 300000) tone(BUZZER, impactOnLand ? 900 : 1500);
  else if (energy > 100000) tone(BUZZER, impactOnLand ? 600 : 1000);
  else noTone(BUZZER);

  // OLED Display
  display.clearDisplay();
  display.setCursor(0, 0);
  display.print("Asteroid: ");
  display.print(asteroidSize);
  display.println(" m");

  display.print("Velocity: ");
  display.print(velocity);
  display.println(" km/s");

  display.print("Impact: ");
  display.println(impactOnLand ? "Land" : "Ocean");

  display.print("Energy: ");
  display.println(energy);

  display.print("Impact Intensity: ");
  display.print(int(intensity * 100));
  display.println("%");

  if (intensity > 0.8) display.println("🌋 Catastrophic!");
  else if (intensity > 0.4) display.println("⚠️ Significant");
  else display.println("Minor Impact");

  display.display();

  // Debug info in Serial Monitor
  Serial.print("Size: "); Serial.print(asteroidSize);
  Serial.print(" | Vel: "); Serial.print(velocity);
  Serial.print(" | Energy: "); Serial.print(energy);
  Serial.print(" | Intensity: "); Serial.print(int(intensity * 100));
  Serial.print("% | Mode: "); Serial.println(impactOnLand ? "Land" : "Ocean");

  delay(150);
}
