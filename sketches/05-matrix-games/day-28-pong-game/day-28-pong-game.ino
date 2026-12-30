/*
  ============================================================================
  Arduino Zero to Hero  |  Pong on the LED Matrix (2 Buttons + Buzzer)
  Original sketch : Day_28_Pong_Game/Day_28_Pong_Game.ino
  Day / module    : Day 28
  Stage           : 05-matrix-games   |   Difficulty: 4/5
  Target board    : Arduino UNO R4 WiFi
  Concepts        : game loop, paddle collision, score & lives, tone() sound effects, frame buffer
  Libraries       : ArduinoGraphics (built-in on R4), Arduino_LED_Matrix (built-in on R4)
  ----------------------------------------------------------------------------
  A complete Pong game on the 8×12 matrix: two buttons move a 2-pixel paddle, a buzzer marks bounces/lives, and 3 lives end the round while tracking high score.
  Pin map         : 8: Up button | 7: Down button | 6: Passive buzzer (+) | On-board: 8×12 LED matrix
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
#include "ArduinoGraphics.h"
#include <Arduino_LED_Matrix.h>

ArduinoLEDMatrix matrix;

// Ball properties
int xPos = 1;
int yPos = 3;
int deltaX = 1;
int deltaY = 1;

// Paddle properties
int pongX = 3;
int pongY = 11;

int buzPin = 6;

int but1 = 8;
int but2 = 7;
int but1Val;
int but2Val;

// Game variables
int dt = 150;
int score = 0;
int highestScore = 0;
int aiCounter = 3;  // Start with 3 lives

// Frame buffer
byte frame[8][12];

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  Serial.begin(9600);
  matrix.begin();
  pinMode(but1, INPUT_PULLUP);
  pinMode(but2, INPUT_PULLUP);
  pinMode(buzPin, OUTPUT);
}

// ---------- loop(): runs forever ----------
void loop() {
  // Clear screen
  for (int i = 0; i < 12; i++) {
    for (int j = 0; j < 8; j++) {
      frame[j][i] = 0;
    }
  }

  // Read buttons
  but1Val = digitalRead(but1);
  but2Val = digitalRead(but2);

  // Move paddle
  if (but1Val == 0 && pongX > 0) {
    pongX = pongX - 1;
  }
  if (but2Val == 0 && pongX < 6) {
    pongX = pongX + 1;
  }

  // Draw ball and paddle
  frame[yPos][xPos] = 1;
  frame[pongX][pongY] = 1;
  frame[pongX+1][pongY] = 1;

  // Show frame
  matrix.renderBitmap(frame, 8, 12);

  // Move ball
  xPos += deltaX;
  yPos += deltaY;

  // Bounce off top/bottom
  if (yPos <= 0 || yPos >= 7) {
    deltaY = -deltaY;
    tone(buzPin, 523, 100);
  }

  // Bounce off paddle
  if (xPos >= 10 && (yPos == pongX || yPos == pongX+1)) {
    deltaX = -deltaX;
    tone(buzPin, 784, 100);
    score++;
    if (score > highestScore){
      highestScore = score;
    }
  }

  // Bounce off left wall
  if (xPos <= 0) {
    deltaX = -deltaX;
    tone(buzPin, 523, 100);
  }

  // Check if ball passes paddle
  if (xPos > 11) {
    aiCounter--;  // Lose one life

    if (aiCounter > 0) {
      // Still have lives left
      tone(buzPin, 330, 200);  // Warning sound
      delay(500);

      // Reset ball but keep playing
      xPos = 1;
      yPos = 3;
      deltaX = 1;
      deltaY = 1;
      pongX = 3;
    } else {
      // No lives left - game over
      tone(buzPin, 440, 300);
      delay(350);
      tone(buzPin, 415, 300);
      delay(350);
      tone(buzPin, 392, 300);
      delay(350);
      tone(buzPin, 370, 500);
      delay(550);

      Serial.println("Game Over");
      Serial.print("Final Score: ");
      Serial.println(score);
      Serial.print("Highest Score: ");
      Serial.println(highestScore);

      // Reset game completely
      xPos = 1;
      yPos = 3;
      deltaX = 1;
      deltaY = 1;
      pongX = 3;
      score = 0;
      aiCounter = 3;  // Reset to 3 lives
      delay(1000);
    }
  }

  delay(dt);
}
