/*
  ============================================================================
  Arduino Zero to Hero  |  Serial Frequency Genie (Function with Return)
  Original sketch : Day_31.1_Passive_Buzzer/Day_31.1_Passive_Buzzer.ino
  Day / module    : Day 31.1
  Stage           : 02-analog-pwm-serial   |   Difficulty: 2/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : user-defined function, return value, Serial.parseInt, tone() / noTone()
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Prompts for a frequency (100–5000 Hz) in Serial Monitor and plays it for 1 second, then stops.
  Pin map         : 8: Passive buzzer (+)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int buzzPin = 8;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  // put your setup code here, to run once:
  Serial.begin(9600);
  pinMode(buzzPin, OUTPUT);
}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:
    playTone();
}
int playTone() {
  int f;
  Serial.println("Input tone frequency (100-5000):");
  while (Serial.available() == 0) {
  }
  f = Serial.parseInt();
  tone(buzzPin,f);
  delay(1000);
  noTone(buzzPin);
  return f;
}
