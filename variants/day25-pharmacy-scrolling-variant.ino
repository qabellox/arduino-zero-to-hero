/* VARIANT (not canonical) — Alternate Day 25 sketch from the nested `Arduino/` replica: same UNO R4 WiFi matrix API, uses a heart bitmap plus scrolling text "Welcome to Qabeel's Pharmacy". */
#include "ArduinoGraphics.h"
#include <Arduino_LED_Matrix.h>

int dt = 50;
int xPos = 3;
int yPos = 4;
int deltaX = 1;
int deltaY = 1;
ArduinoLEDMatrix matrix;
String text = "  Welcome to Qabeel's Pharmacy ";  // Added extra space at the end for better scrolling

void setup() {
  Serial.begin(9600);
  matrix.begin();
}

void loop() {
  // Draw the heart
  const uint32_t heart[] = {
    0x3184a444,
    0x44042081,
    0x100a0040
  };

  
  // Scroll the text
  matrix.beginDraw();
  matrix.textScrollSpeed(50); 
  matrix.textFont(Font_5x7);
  matrix.beginText(0, 1, 255, 0, 0);  // Red text
  matrix.println(text);
  matrix.endText(SCROLL_LEFT);
  matrix.endDraw();
  
    matrix.loadFrame(heart);
  delay(1000);  // Show heart for 1 second

  delay(3000);  // Show scrolling text for 3 seconds
}