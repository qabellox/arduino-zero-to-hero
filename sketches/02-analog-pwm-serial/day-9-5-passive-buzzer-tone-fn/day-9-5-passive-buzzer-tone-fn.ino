/*
  ============================================================================
  Arduino Zero to Hero  |  Potentiometer Pitch with tone()
  Original sketch : Day_9.5_Passive_Buzzer_with_Potentiometer__Deepseek_/Day_9.5_Passive_Buzzer_with_Potentiometer__Deepseek_.ino
  Day / module    : Day 9.5
  Stage           : 02-analog-pwm-serial   |   Difficulty: 2/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : tone(), map(), passive buzzer, frequency 50–4000 Hz
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Replaces the hand-rolled square wave with Arduino's `tone()`, mapping the potentiometer to 50–4000 Hz.
  Pin map         : A0: Potentiometer wiper | 8: Passive buzzer (+)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int buzzPin = 8;
int potPin = A0;
int potVal;
int toneVal;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  pinMode(buzzPin, OUTPUT);
  pinMode(potPin, INPUT);
}

// ---------- loop(): runs forever ----------
void loop() {
  potVal = analogRead(potPin);

  // Better frequency mapping (50Hz-4000Hz range)
  toneVal = map(potVal, 0, 1023, 50, 4000);

  // Use Arduino's built-in tone() function
  tone(buzzPin, toneVal);

  // Small delay to allow reading changes
  delay(20);

  // Optional: Add this if you want the tone to stop below a threshold
  // if(potVal < 50) noTone(buzzPin);
}
