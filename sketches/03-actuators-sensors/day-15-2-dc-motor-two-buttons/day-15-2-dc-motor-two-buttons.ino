/*
  ============================================================================
  Arduino Zero to Hero  |  Two-Button DC Motor Speed & Direction
  Original sketch : Day_15_DC_Motor_with_Push_Buttons/Day_15_DC_Motor_with_Push_Buttons.ino
  Day / module    : Day 15
  Stage           : 03-actuators-sensors   |   Difficulty: 3/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : PWM speed ramp, direction control, INPUT_PULLUP, state clamping
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Button 1 drives the motor forward and ramps speed; button 2 reverses direction and ramps; releasing both stops the motor.
  Pin map         : 5: Driver EN / PWM | 4: Driver IN1 | 3: Driver IN2 | 8: Forward button | 9: Reverse button
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int speedPin = 5;
int dir1 = 4;
int dir2 = 3;
int Speed = 0;
int bpin1 = 8;
int bpin2 = 9;
int bval1;
int bval2;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  // Set pin modes
  pinMode(speedPin, OUTPUT);
  pinMode(dir1, OUTPUT);
  pinMode(dir2, OUTPUT);
  pinMode(bpin1, INPUT_PULLUP);  // Fixed semicolon to comma
  pinMode(bpin2, INPUT_PULLUP);  // Fixed semicolon to comma
  Serial.begin(9600);
}

// ---------- loop(): runs forever ----------
void loop() {
  // Read button states (digitalRead for pullup buttons)
  bval1 = digitalRead(bpin1);
  bval2 = digitalRead(bpin2);

  // Button 1 handling (increase speed, forward direction)
  if (bval1 == LOW && Speed < 255) {
    digitalWrite(dir1, HIGH);
    digitalWrite(dir2, LOW);

    if (Speed <= 100) {
      Speed += 100;  //
    } else {
      Speed += 10;   //
    }

    // Ensure we don't exceed 255
    if (Speed > 255) {
      Speed = 255;
    }

    delay(100);  // Debounce delay
  }

  else if (bval2 == LOW) {
    digitalWrite(dir1, LOW);
    digitalWrite(dir2, HIGH);

    if (Speed <= 100) {
      Speed += 100;  // Big jump at low speeds
    } else {
      Speed += 10;   // Smaller increments at higher speeds
    }

    // Ensure we don't exceed 255
    if (Speed > 255) {
      Speed = 255;
    }

    delay(100);  // Debounce delay
  }
  // No buttons pressed - stop motor
  else if (bval1 == HIGH && bval2 == HIGH) {
    Speed = 0;
  }

  analogWrite(speedPin, Speed);

}
