/*
  ============================================================================
  Arduino Zero to Hero  |  LED Matrix Scrolling Name Banner
  Original sketch : Day_25_LED_Matrix/Day_25_LED_Matrix.ino
  Day / module    : Day 25
  Stage           : 05-matrix-games   |   Difficulty: 2/5
  Target board    : Arduino UNO R4 WiFi
  Concepts        : Arduino_LED_Matrix, ArduinoGraphics, Font_5x7, textScrollSpeed, RGB text colour
  Libraries       : Arduino_LED_Matrix (built-in on R4), ArduinoGraphics (built-in on R4)
  ----------------------------------------------------------------------------
  Scrolls 'My Name is Qabello' in red across the UNO R4 WiFi's built-in 8×12 LED matrix.
  Pin map         : On-board: 8×12 LED matrix
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
#include <Arduino_LED_Matrix.h>
#include "ArduinoGraphics.h"

ArduinoLEDMatrix matrix;
String text = "My Name is Qabello";

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  Serial.begin(9600);
  matrix.begin();
}

// ---------- loop(): runs forever ----------
void loop() {
  matrix.beginDraw();
  matrix.textScrollSpeed(50);
  matrix.textFont(Font_5x7);
  matrix.beginText(0, 1,255,0,0);
  matrix.println(text);
  matrix.endText(SCROLL_LEFT);
  matrix.endDraw();

  delay(100);
}
