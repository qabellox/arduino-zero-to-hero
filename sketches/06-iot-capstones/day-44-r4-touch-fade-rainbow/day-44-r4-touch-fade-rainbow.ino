/*
  ============================================================================
  Arduino Zero to Hero  |  Touch Rainbow with Smooth Fade-Out
  Original sketch : Day_44_Faded_HUE_LED/Day_44_Faded_HUE_LED.ino
  Day / module    : Day 44
  Stage           : 06-iot-capstones   |   Difficulty: 4/5
  Target board    : Arduino UNO R4 WiFi
  Concepts        : fade in / fade out, millis() state timer, brightness slew rate, NeoPixel HSV
  Libraries       : Adafruit NeoPixel
  ----------------------------------------------------------------------------
  Fades the built-in rainbow in quickly on touch (+20 per frame) and slowly out (−2 per frame) 5 seconds after the last touch, slowing the hue rotation as it fades.
  Pin map         : 48: Built-in NeoPixel data | T2: Built-in capacitive touch pad
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
 #include <Adafruit_NeoPixel.h>

#define RGB_PIN 48
#define NUM_PIXELS 1

Adafruit_NeoPixel pixel(NUM_PIXELS, RGB_PIN, NEO_GRB + NEO_KHZ800);
unsigned long touchEndTime = 0;  // When touch ended
bool isFadingOut = false;
int brightness = 0;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  pixel.begin();
  pixel.setBrightness(0);  // Start OFF
  Serial.begin(115200);
}

// ---------- loop(): runs forever ----------
void loop() {
  static uint16_t hue = 0;

  // TOUCH DETECTED
  if (touchRead(T2) > 20000) {
    touchEndTime = millis() + 5000;  // Set "fade out" time to 5 seconds from NOW
    isFadingOut = false;

    // FADE IN quickly
    if (brightness < 100) {
      brightness += 20;  // Fast fade in
      if (brightness > 100) brightness = 100;
      pixel.setBrightness(brightness);
    }
  }

  // Check if 5 seconds passed since last touch
  if (millis() > touchEndTime && brightness > 0) {
    // Start fading out
    brightness -= 2;  // Slow fade out
    if (brightness < 0) brightness = 0;
    pixel.setBrightness(brightness);
    isFadingOut = true;
  }

  // Update rainbow colors
  uint32_t color = pixel.gamma32(pixel.ColorHSV(hue));
  pixel.setPixelColor(0, color);
  pixel.show();

  // Move rainbow (slower when fading out)
  if (isFadingOut) {
    hue += 128;  // Slower rainbow when fading out
    delay(60);
  } else {
    hue += 256;  // Normal speed
    delay(40);
  }

  // Debug info
  Serial.print("Brightness: ");
  Serial.print(brightness);
  Serial.print(" | Rainbow active: ");
  Serial.println(brightness > 0 ? "YES" : "NO");
}
