/*
  ============================================================================
  Arduino Zero to Hero  |  Potentiometer Threshold Alarm (Active Buzzer)
  Original sketch : Day_9.2_Active_Buzzer_with_Potentiometer/Day_9.2_Active_Buzzer_with_Potentiometer.ino
  Day / module    : Day 9.2
  Stage           : 02-analog-pwm-serial   |   Difficulty: 1/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : analogRead, if / else, threshold = 1000, active buzzer
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Sounds an active buzzer whenever the potentiometer reading exceeds 1000 and prints the live ADC value.
  Pin map         : A0: Potentiometer wiper | 8: Active buzzer (+)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int buzzPin = 8;
int potVal;
int potPin = A0;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  Serial.begin(9600);
  pinMode(buzzPin, OUTPUT);
  pinMode(potPin, INPUT);
}

// ---------- loop(): runs forever ----------
void loop() {
  potVal = analogRead(potPin);
  Serial.println(potVal);

  if (potVal > 1000) {
    digitalWrite(buzzPin, HIGH);  // Turn buzzer on
  } else {
    digitalWrite(buzzPin, LOW);   // Turn buzzer off
  }

  delay(100);  // Small delay for stability
}
