/*
  ============================================================================
  Arduino Zero to Hero  |  Bouncing Ball Frame-Buffer Animation
  Original sketch : Day_27_Bouncing_Ball/Day_27_Bouncing_Ball.ino
  Day / module    : Day 27
  Stage           : 05-matrix-games   |   Difficulty: 3/5
  Target board    : Arduino UNO R4 WiFi
  Concepts        : 2D frame buffer, byte frame[8][12], renderBitmap, velocity inversion, edge collision
  Libraries       : ArduinoGraphics (built-in on R4), Arduino_LED_Matrix (built-in on R4)
  ----------------------------------------------------------------------------
  Animates a single pixel bouncing around the 8×12 matrix using a 2D byte array cleared and re-rendered each frame.
  Pin map         : On-board: 8×12 LED matrix
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
#include "ArduinoGraphics.h"
#include <Arduino_LED_Matrix.h>

ArduinoLEDMatrix matrix;

// Ball properties
int xPos = 3;
int yPos = 4;
int deltaX = 1;
int deltaY = 1;

// Frame buffer for the matrix
byte frame[8][12];

// Animation settings
int dt = 100;  // Delay between frames in ms

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  Serial.begin(9600);
  matrix.begin();

  // Initialize all LEDs to off
  for (int i = 0; i < 12; i++) {
    for (int j = 0; j < 8; j++) {
      frame[j][i] = 0;
    }
  }
}

// ---------- loop(): runs forever ----------
void loop() {
  // Clear the previous position
  for (int i = 0; i < 12; i++) {
    for (int j = 0; j < 8; j++) {
      frame[j][i] = 0;
    }
  }

  // Set the new ball position
  frame[yPos][xPos] = 1;

  // Render the frame
  matrix.renderBitmap(frame, 8, 12);

  // Update position
  xPos += deltaX;
  yPos += deltaY;

  // Bounce off the edges
  if (xPos <= 0 || xPos >= 11) deltaX = -deltaX;
  if (yPos <= 0 || yPos >= 7) deltaY = -deltaY;

  delay(dt);
}
