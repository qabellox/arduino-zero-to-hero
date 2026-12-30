/*
  ============================================================================
  Arduino Zero to Hero  |  Tilt-Switch Safety Cutoff for DC Motor
  Original sketch : Day_16_DC_motor_with_Tilt_Switch/Day_16_DC_motor_with_Tilt_Switch.ino
  Day / module    : Day 16 (variant)
  Stage           : 03-actuators-sensors   |   Difficulty: 2/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : tilt switch, INPUT_PULLUP, fail-safe stop, PWM speed
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Runs the motor forward at a conservative PWM speed (180) only while the tilt switch is closed; otherwise cuts power to zero.
  Pin map         : 7: Tilt switch | 5: Driver EN / PWM | 4: Driver IN1 | 3: Driver IN2
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int speedPin = 5;    // PWM pin for speed
int dir1 = 4;        // Direction pin 1
int dir2 = 3;        // Direction pin 2
int Speed = 180;     // Reduced from 255 for safety (0-255)
int tiltPin = 7;     // Tilt sensor pin
int tiltVal;         // Stores tilt state

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  pinMode(tiltPin, INPUT_PULLUP);  // Tilt sensor with pull-up
  pinMode(speedPin, OUTPUT);
  pinMode(dir1, OUTPUT);
  pinMode(dir2, OUTPUT);
}

// ---------- loop(): runs forever ----------
void loop() {
  tiltVal = digitalRead(tiltPin);  // Read tilt sensor

  if (tiltVal == LOW) {  // Sensor activated (pulled LOW)
    // Move forward
    digitalWrite(dir1, HIGH);
    digitalWrite(dir2, LOW);
    analogWrite(speedPin, Speed);  // PWM speed control
  }
  else {
    // Stop motor
    digitalWrite(dir1, LOW);
    digitalWrite(dir2, LOW);
    analogWrite(speedPin, 0);  // Important to stop motor
  }
}
