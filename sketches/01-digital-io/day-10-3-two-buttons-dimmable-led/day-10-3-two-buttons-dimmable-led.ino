/*
  ============================================================================
  Arduino Zero to Hero  |  Two-Button Dimmable LED with Buzzer Limits
  Original sketch : Day_10.3_Push_Buttons_with_Dimmable_LED/Day_10.3_Push_Buttons_with_Dimmable_LED.ino
  Day / module    : Day 10.3
  Stage           : 01-digital-io   |   Difficulty: 2/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : PWM analogWrite, external pull-up, clamping, buzzer feedback, debounce
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  One button increases LED brightness in steps of 10, the other decreases it; hitting 0 or 255 sounds a 500 ms buzzer warning.
  Pin map         : 7: Button 1 (brighter) | 2: Button 2 (dimmer) | 9: Red LED (anode via 220 Ω) | 4: Buzzer
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int buttonPin1 = 7;
int buttonPin2 = 2;
int buzzPin = 4;
int redPin = 9;

int buttonVal1;
int buttonVal2;
int redVal = 0;
int wait = 500;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  Serial.begin(9600);
  pinMode(buttonPin1, INPUT);  // Using EXTERNAL pull-up resistor
  pinMode(buttonPin2, INPUT);  // Using EXTERNAL pull-up resistor
  pinMode(redPin, OUTPUT);
  pinMode(buzzPin, OUTPUT);
  analogWrite(redPin, redVal); // Initialize LED
}

// ---------- loop(): runs forever ----------
void loop() {
  // Read buttons (will be LOW when pressed due to pull-up wiring)
  buttonVal1 = digitalRead(buttonPin1);
  buttonVal2 = digitalRead(buttonPin2);

  // Your original serial print for debugging
  Serial.print("Button 1 = ");
  Serial.println(buttonVal1);
  Serial.print("Button 2 = ");
  Serial.println(buttonVal2);

  // Your original button logic (now checking for LOW)
  if (buttonVal1 == LOW) {
    redVal = redVal + 10;
    delay(50); // Small debounce delay
  }

  if (buttonVal2 == LOW) {
    redVal = redVal - 10;
    delay(50); // Small debounce delay
  }

  // Your original limits checking
  redVal = constrain(redVal, 0, 255);
  if (redVal > 255) {
    redVal = 255;
    digitalWrite(buzzPin, HIGH);
    delay(wait);
    digitalWrite(buzzPin, LOW);
  }

  if (redVal < 0) {
    redVal = 0;
    digitalWrite(buzzPin, HIGH);
    delay(wait);
    digitalWrite(buzzPin, LOW);
  }

  analogWrite(redPin, redVal);
  delay(wait); // Your original loop delay
}
