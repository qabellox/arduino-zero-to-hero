/*
  ============================================================================
  Arduino Zero to Hero  |  LED Matrix Custom Bitmaps (Smiley & Heart)
  Original sketch : Day_26_LED_Trial/Day_26_LED_Trial.ino
  Day / module    : Day 26
  Stage           : 05-matrix-games   |   Difficulty: 2/5
  Target board    : Arduino UNO R4 WiFi
  Concepts        : bit-packed frame, uint32_t bitmap, loadFrame, frame animation
  Libraries       : Arduino_LED_Matrix (built-in on R4)
  ----------------------------------------------------------------------------
  Alternates a smiley face and a heart bitmap on the built-in matrix every 500 ms, showing how 8×12 monochrome frames are packed into three 32-bit words.
  Pin map         : On-board: 8×12 LED matrix
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
#include "Arduino_LED_Matrix.h"

ArduinoLEDMatrix matrix;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  Serial.begin(115200);
  matrix.begin();
}

const uint32_t happy[] = {
    0x19819,
    0x80000001,
    0x81f8000
};
const uint32_t heart[] = {
    0x3184a444,
    0x44042081,
    0x100a0040
};

// ---------- loop(): runs forever ----------
void loop(){
  matrix.loadFrame(happy);
  delay(500);

  matrix.loadFrame(heart);
  delay(500);
}
