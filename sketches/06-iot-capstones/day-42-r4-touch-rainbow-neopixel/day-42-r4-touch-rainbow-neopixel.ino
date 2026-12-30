/*
  ============================================================================
  Arduino Zero to Hero  |  Capacitive-Touch Rainbow on Built-in NeoPixel
  Original sketch : Day_42_Built_in_RGB_LED/Day_42_Built_in_RGB_LED.ino
  Day / module    : Day 42
  Stage           : 06-iot-capstones   |   Difficulty: 3/5
  Target board    : Arduino UNO R4 WiFi
  Concepts        : touchRead(), Adafruit_NeoPixel, ColorHSV / gamma32, millis() timer, non-blocking timeout
  Libraries       : Adafruit NeoPixel
  ----------------------------------------------------------------------------
  Touch the on-board T2 pad to trigger a 10-second HSV rainbow on the built-in NeoPixel (pin 48); it turns off automatically when the timer expires.
  Pin map         : 48: Built-in NeoPixel data | T2: Built-in capacitive touch pad
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
#include <Adafruit_NeoPixel.h>

#define RGB_PIN 48
#define NUM_PIXELS 1

Adafruit_NeoPixel pixel(NUM_PIXELS, RGB_PIN, NEO_GRB + NEO_KHZ800);
unsigned long touchEndTime = 0;  // When rainbow should stop

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  pixel.begin();
  pixel.setBrightness(100);
  Serial.begin(115200);
}

// ---------- loop(): runs forever ----------
void loop() {
  static uint16_t hue = 0;

  // Check if touching NOW
  if (touchRead(T2) > 20000) {
    touchEndTime = millis() + 10000;  // Reset timer: 10 seconds from NOW
  }

  // If we're within the 10-second window after last touch
  if (millis() < touchEndTime) {
    // Continue rainbow
    uint32_t color = pixel.gamma32(pixel.ColorHSV(hue));
    pixel.setPixelColor(0, color);
    pixel.show();

    hue += 256;
    delay(40);  // This is fine - it's the rainbow animation delay
    Serial.println("Rainbow running...");
  } else {
    // 10 seconds passed - turn off
    pixel.clear();
    pixel.show();
    Serial.println("LED off");
  }
}
