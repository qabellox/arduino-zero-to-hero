/*
  ============================================================================
  Arduino Zero to Hero  |  3-State DC Motor Controller (Forward / Stop / Reverse)
  Original sketch : Day_32_DC_Motor_pushbutton_Potentiometer/Day_32_DC_Motor_pushbutton_Potentiometer.ino
  Day / module    : Day 32
  Stage           : 03-actuators-sensors   |   Difficulty: 3/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : state machine, modulo counter, rising/falling edge, map analog → PWM
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  A single button cycles the motor through Forward → Stop → Reverse, while a potentiometer sets PWM speed.
  Pin map         : 10: Driver IN1 (forward) | 9: Driver IN2 (reverse) | 4: Mode button | A0: Speed potentiometer wiper
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int fi = 10;
int bi = 9;
int butPin = 4;
int potPin = A0;

// Move these variables outside loop() so they persist
int oldVal = 1;
int buttonPressed = 0;  // Track if button was pressed
int butOld = 1;         // Track previous button state
int butCount = 0;       // Count button presses
int rem = 0;            // Remainder for state machine

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  Serial.begin(9600);
  pinMode(bi, OUTPUT);
  pinMode(fi, OUTPUT);
  pinMode(butPin, INPUT_PULLUP);
  pinMode(potPin, INPUT);
}

// ---------- loop(): runs forever ----------
void loop() {
  int potVal = analogRead(potPin);
  int butVal = digitalRead(butPin);
  int speed = map(potVal, 0, 1023, 0, 255);

  // Detect button press (transition from HIGH to LOW)
  if (butVal == LOW && butOld == HIGH) {
    butCount++;
    rem = butCount % 3;

    // If switching to stop mode (rem == 1)
    if (rem == 1) {
      analogWrite(fi, 0);
      analogWrite(bi, 0);
      delay(1000);  // Brief pause when stopping
    }
  }

  butOld = butVal;  // Save current button state for next comparison

  // Control motor based on current mode
  if (rem == 0) {
    // Forward mode
    analogWrite(fi, speed);
    analogWrite(bi, 0);
  } else if (rem == 2) {
    // Reverse mode
    analogWrite(fi, 0);
    analogWrite(bi, speed);
  }

  delay(10);  // Small delay for stability
}
