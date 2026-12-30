/*
  ============================================================================
  Arduino Zero to Hero  |  AI Ping Pong — 5-Level Game with OLED HUD
  Original sketch : Day_28.1_AI_Ping_Pong/Day_28.1_AI_Ping_Pong.ino
  Day / module    : Day 28.1
  Stage           : 05-matrix-games   |   Difficulty: 5/5
  Target board    : Arduino UNO R4 WiFi
  Concepts        : AI opponent, state machine, millis() debouncing, 5 difficulty levels, OLED HUD, graceful sensor fallback, special effects
  Libraries       : ArduinoGraphics (built-in on R4), Arduino_LED_Matrix (built-in on R4), Adafruit GFX Library, Adafruit SSD1306
  ----------------------------------------------------------------------------
  The largest original sketch (~600 lines): a 5-level AI Ping Pong game on the LED matrix with an OLED score HUD, countdowns, pause, zigzag and speed-boost effects, and sound cues.
  Pin map         : SDA: SSD1306 OLED SDA | SCL: SSD1306 OLED SCL | 8: Up button | 7: Down button | 5: YES / Pause button | 4: NO / Pause button | 6: Passive buzzer (+) | On-board: 8×12 LED matrix
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
#include "ArduinoGraphics.h"
#include <Arduino_LED_Matrix.h>
#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

ArduinoLEDMatrix matrix;

// OLED display setup
#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64
#define OLED_RESET -1
Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, OLED_RESET);

bool oledFound = false;

// Ball properties
int xPos;
int yPos;
int deltaX;
int deltaY;
float ballSpeedMultiplier = 1.0;

// Player paddle (right side)
int pongX = 3;
int pongY = 11;

// AI paddle (left side)
int aiX = 3;
int aiY = 0;

int buzPin = 6;

// Button pins
int upButton = 8;
int downButton = 7;
int yesButton = 5;
int noButton = 4;

// Game variables
int baseDt = 150;
int dt;
int score = 0;
int aiScore = 0;
int aiDifficulty = 1;
bool gameActive = false;
bool askingForRestart = false;
bool askingForNextLevel = false;
bool gameStarted = false;
bool gamePaused = false;
int countdown = 3;

// Special effects variables
bool zigzagMode = false;
int zigzagCounter = 0;
bool speedBoostActive = false;
int speedBoostCounter = 0;
int unexpectedCounter = 0;

// Button debouncing
unsigned long lastButtonTime = 0;
const int debounceDelay = 150;

// Frame buffer
byte frame[8][12];

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  Serial.begin(9600);
  matrix.begin();
  randomSeed(analogRead(A0));  // vary AI and ball effects between power-ons

  // Initialize buttons
  pinMode(upButton, INPUT_PULLUP);
  pinMode(downButton, INPUT_PULLUP);
  pinMode(yesButton, INPUT_PULLUP);
  pinMode(noButton, INPUT_PULLUP);
  pinMode(buzPin, OUTPUT);

  // Initialize SSD1306 OLED - try both common addresses
  if(display.begin(SSD1306_SWITCHCAPVCC, 0x3C) || display.begin(SSD1306_SWITCHCAPVCC, 0x3D)) {
    oledFound = true;
    showStartScreen();
  } else {
    Serial.println("SSD1306 OLED not found!");
    // Play error sound
    playTone(440, 200);
    delay(250);
    playTone(440, 200);
    delay(250);
    playTone(440, 500);
  }

  // Wait for button press to start
  waitForButtonPress();
}

void showStartScreen() {
  display.clearDisplay();
  display.setTextSize(2);
  display.setTextColor(SSD1306_WHITE);
  display.setCursor(15, 10);
  display.println("PING PONG");
  display.setTextSize(1);
  display.setCursor(25, 40);
  display.println("Press any button");
  display.display();
}

void waitForButtonPress() {
  while(digitalRead(upButton) && digitalRead(downButton) &&
        digitalRead(yesButton) && digitalRead(noButton)) {
    delay(50);
  }
  playTone(523, 100);
  delay(150);

  // Start countdown
  startCountdown();
}

void playTone(int frequency, int duration) {
  tone(buzPin, frequency, duration);
}

void startCountdown() {
  for (int i = 3; i > 0; i--) {
    if (oledFound) {
      display.clearDisplay();
      display.setTextSize(3);
      display.setTextColor(SSD1306_WHITE);
      display.setCursor(52, 20);
      display.println(i);
      display.display();
    }
    playTone(523 + (100 * (4 - i)), 500);
    delay(1000);
  }

  if (oledFound) {
    display.clearDisplay();
    display.setTextSize(2);
    display.setCursor(45, 25);
    display.println("GO!");
    display.display();
  }
  playTone(1047, 300);
  delay(500);

  gameActive = true;
  gameStarted = true;
  resetBall(true);
}

void miniCountdown() {
  for (int i = 3; i > 0; i--) {
    if (oledFound) {
      display.clearDisplay();
      display.setTextSize(2);
      display.setTextColor(SSD1306_WHITE);
      display.setCursor(55, 25);
      display.println(i);
      display.display();
    }
    playTone(523 + (100 * (4 - i)), 300);
    delay(800);
  }

  if (oledFound) {
    display.clearDisplay();
    display.setTextSize(1);
    display.setCursor(45, 30);
    display.println("RESUME!");
    display.display();
  }
  playTone(1047, 200);
  delay(300);
}

void resetBall(bool towardPlayer) {
  xPos = 6;
  yPos = random(2, 6);

  if (towardPlayer) {
    deltaX = 1;
  } else {
    deltaX = -1;
  }

  deltaY = random(0, 2) * 2 - 1;

  if (random(0, 100) < 30) {
    deltaY = -deltaY;
  }

  // Reset special effects
  zigzagMode = false;
  speedBoostActive = false;

  // Apply level-based speed
  dt = baseDt / ballSpeedMultiplier;

  // Chance for special effects based on player's score and level
  if (score > 6) {
    int effectChance = min(30 + (score - 6) * 5 + (aiDifficulty - 1) * 10, 70);

    if (random(0, 100) < effectChance) {
      if (random(0, 100) < 50) {
        zigzagMode = true;
        zigzagCounter = 0;
      } else {
        speedBoostActive = true;
        speedBoostCounter = 0;
        dt /= 1.5; // Speed boost
      }
    }
  }
}

// ---------- loop(): runs forever ----------
void loop() {
  if (!gameStarted) {
    waitForButtonPress();
    return;
  }

  // Read all buttons with debouncing
  unsigned long currentTime = millis();
  int but1Val = digitalRead(upButton);
  int but2Val = digitalRead(downButton);
  int yesVal = digitalRead(yesButton);
  int noVal = digitalRead(noButton);

  // Handle pause functionality - only when not in question screens
  if ((yesVal == 0 || noVal == 0) && currentTime - lastButtonTime > debounceDelay &&
      gameActive && !askingForRestart && !askingForNextLevel) {
    lastButtonTime = currentTime;
    gamePaused = !gamePaused;

    if (gamePaused) {
      if (oledFound) {
        display.clearDisplay();
        display.setTextSize(2);
        display.setCursor(30, 25);
        display.println("PAUSED");
        display.setTextSize(1);
        display.setCursor(20, 45);
        display.println("Press to resume");
        display.display();
      }
      playTone(392, 200);
    } else {
      // Show countdown when resuming
      miniCountdown();
    }
  }

  if (gamePaused) {
    delay(100);
    return;
  }

  if (askingForRestart) {
    // Handle restart question after losing
    if (oledFound) {
      display.clearDisplay();
      display.setTextSize(1);
      display.setCursor(10, 0);
      display.println("GAME OVER");
      display.setCursor(0, 20);
      display.print("Score: ");
      display.print(score);
      display.print("-");
      display.println(aiScore);
      display.setCursor(0, 35);
      display.println("Play again?");
      display.setCursor(15, 50);
      display.println("YES    NO");
      display.display();
    }

    if (yesVal == 0 && currentTime - lastButtonTime > debounceDelay) {
      lastButtonTime = currentTime;
      playTone(1047, 200);
      score = 0;
      aiScore = 0;
      aiDifficulty = 1;
      ballSpeedMultiplier = 1.0;
      pongX = 3;
      aiX = 3;
      askingForRestart = false;
      delay(300);
      startCountdown();
    }

    if (noVal == 0 && currentTime - lastButtonTime > debounceDelay) {
      lastButtonTime = currentTime;
      playTone(523, 200);
      if (oledFound) {
        display.clearDisplay();
        display.setTextSize(1);
        display.setCursor(25, 25);
        display.println("Thanks for");
        display.setCursor(35, 40);
        display.println("playing!");
        display.display();
      }
      // Reset game state and wait for button press
      gameStarted = false;
      askingForRestart = false;
      score = 0;
      aiScore = 0;
      aiDifficulty = 1;
      ballSpeedMultiplier = 1.0;
      showStartScreen();
    }
    delay(100);
    return;
  }
  else if (askingForNextLevel) {
    // Handle next level question after winning
    if (oledFound) {
      display.clearDisplay();
      display.setTextSize(1);
      display.setCursor(10, 0);
      display.println("YOU WIN!");
      display.setCursor(0, 20);
      display.print("Score: ");
      display.print(score);
      display.print("-");
      display.println(aiScore);
      display.setCursor(0, 35);
      display.println("Next level?");
      display.setCursor(15, 50);
      display.println("YES    NO");
      display.display();
    }

    if (yesVal == 0 && currentTime - lastButtonTime > debounceDelay) {
      lastButtonTime = currentTime;
      playTone(1047, 200);

      // Increase difficulty for next level
      if (aiDifficulty < 5) {
        aiDifficulty++;
        ballSpeedMultiplier += 0.2;
      } else {
        // Player beat all levels!
        if (oledFound) {
          display.clearDisplay();
          display.setTextSize(1);
          display.setCursor(10, 0);
          display.println("CONGRATULATIONS!");
          display.setCursor(15, 20);
          display.println("You beat all");
          display.setCursor(25, 35);
          display.println("5 levels!");
          display.setCursor(10, 50);
          display.println("PONG CHAMPION!");
          display.display();
        }
        // Victory fanfare
        for (int i = 0; i < 5; i++) {
          playTone(880 + (i * 100), 150);
          delay(200);
        }
        delay(3000);
        // Reset to level 1
        aiDifficulty = 1;
        ballSpeedMultiplier = 1.0;
      }

      score = 0;
      aiScore = 0;
      askingForNextLevel = false;

      // Show level message
      if (oledFound) {
        display.clearDisplay();
        display.setTextSize(2);
        display.setCursor(25, 20);
        display.print("LEVEL ");
        display.println(aiDifficulty);
        display.display();
      }
      delay(1500);
      startCountdown();
    }

    if (noVal == 0 && currentTime - lastButtonTime > debounceDelay) {
      lastButtonTime = currentTime;
      playTone(523, 200);
      // Reset game state and wait for button press
      gameStarted = false;
      askingForNextLevel = false;
      score = 0;
      aiScore = 0;
      aiDifficulty = 1;
      ballSpeedMultiplier = 1.0;
      showStartScreen();
    }
    delay(100);
    return;
  }
  else if (gameActive) {
    // Clear LED matrix screen
    for (int i = 0; i < 12; i++) {
      for (int j = 0; j < 8; j++) {
        frame[j][i] = 0;
      }
    }

    // Move player paddle with smoother control
    if (but1Val == 0 && pongX > 0 && currentTime - lastButtonTime > debounceDelay/3) {
      pongX = pongX - 1;
      lastButtonTime = currentTime;
    }
    if (but2Val == 0 && pongX < 6 && currentTime - lastButtonTime > debounceDelay/3) {
      pongX = pongX + 1;
      lastButtonTime = currentTime;
    }

    // Enhanced AI - follows the ball with some imperfection based on difficulty
    if (yPos > aiX + 1 && aiX < 6) {
      if (random(0, 100) < (70 + (aiDifficulty * 6))) {
        aiX = aiX + 1;
      }
    }
    if (yPos < aiX && aiX > 0) {
      if (random(0, 100) < (70 + (aiDifficulty * 6))) {
        aiX = aiX - 1;
      }
    }

    // Draw ball and paddles on LED matrix
    frame[yPos][xPos] = 1;
    frame[pongX][pongY] = 1;
    frame[pongX+1][pongY] = 1;
    frame[aiX][aiY] = 1;
    frame[aiX+1][aiY] = 1;

    // Show frame on LED matrix
    matrix.renderBitmap(frame, 8, 12);

    // Update OLED with score
    if (oledFound) {
      display.clearDisplay();
      display.setTextSize(1);
      display.setCursor(5, 0);
      display.print("PLAYER: ");
      display.println(score);
      display.setCursor(70, 0);
      display.print("AI: ");
      display.println(aiScore);
      display.setCursor(40, 15);
      display.print("LEVEL: ");
      display.println(aiDifficulty);

      // Show active effects
      display.setCursor(0, 30);
      if (zigzagMode) {
        display.print("ZIGZAG!");
      } else if (speedBoostActive) {
        display.print("SPEED BOOST!");
      } else if (score > 6) {
        display.print("WARNING: TRICKS!");
      }

      display.display();
    }

    // Move ball with special effects
    int prevX = xPos;
    int prevY = yPos;

    xPos += deltaX;
    yPos += deltaY;

    // Handle zigzag motion
    if (zigzagMode) {
      zigzagCounter++;
      if (zigzagCounter % 2 == 0) {
        deltaY = (zigzagCounter % 4 < 2) ? 1 : -1;
      }
    }

    // Handle speed boost
    if (speedBoostActive) {
      speedBoostCounter++;
      if (speedBoostCounter > 20) {
        speedBoostActive = false;
        dt = baseDt / ballSpeedMultiplier; // Reset to normal speed
      }
    }

    // Random unexpected direction changes (more likely when player is winning)
    unexpectedCounter++;
    if (unexpectedCounter > 5 && score > aiScore && xPos > 3 && xPos < 9) {
      int chance = min(5 + (score - aiScore) * 2 + (aiDifficulty - 1) * 3, 25);
      if (random(0, 100) < chance) {
        deltaY = random(0, 2) * 2 - 1;
        unexpectedCounter = 0;
        playTone(392, 50);
      }
    }

    // Bounce off top/bottom
    if (yPos <= 0 || yPos >= 7) {
      // Ensure we don't get stuck at the edge
      if (yPos <= 0) yPos = 0;
      if (yPos >= 7) yPos = 7;

      deltaY = -deltaY;
      if (random(0, 100) < 20) {
        deltaY += random(-1, 2);
        if (deltaY > 2) deltaY = 2;
        if (deltaY < -2) deltaY = -2;
        if (deltaY == 0) deltaY = 1;
      }
      playTone(523, 100);
    }

    // Random bounce in the middle of the matrix (more likely in higher levels)
    if (xPos > 3 && xPos < 8 && random(0, 100) < (5 + aiDifficulty * 2)) {
      deltaY = -deltaY;
      playTone(392, 50);
    }

    // Improved collision detection with paddles
    // Check for player paddle collision
    if (xPos >= 10 && deltaX > 0) {
      if (yPos >= pongX && yPos <= pongX+1) {
        deltaX = -deltaX;
        // Change angle based on where ball hits the paddle
        if (yPos == pongX) {
          deltaY = -1;
        } else {
          deltaY = 1;
        }
        playTone(784, 100);
      }
    }

    // Check for AI paddle collision
    if (xPos <= 1 && deltaX < 0) {
      if (yPos >= aiX && yPos <= aiX+1) {
        deltaX = -deltaX;
        // AI can also affect ball angle
        if (yPos == aiX) {
          deltaY = -1;
        } else {
          deltaY = 1;
        }
        playTone(659, 100);
      }
    }

    // Player scores (ball passes AI paddle)
    if (xPos < 0) {
      playTone(880, 300);
      score++;

      if (score >= 11) {
        for (int i = 0; i < 3; i++) {
          playTone(880, 100);
          delay(150);
          playTone(1047, 100);
          delay(150);
        }

        askingForNextLevel = true;
      } else {
        resetBall(false);
        delay(500);
      }
    }

    // AI scores (ball passes player paddle)
    if (xPos > 11) {
      playTone(220, 300);
      aiScore++;

      if (aiScore >= 11) {
        playTone(440, 300);
        delay(350);
        playTone(392, 300);
        delay(350);
        playTone(349, 500);
        delay(550);

        askingForRestart = true;
      } else {
        resetBall(true);
        delay(500);
      }
    }

    delay(dt);
  }
}
