/*
  ============================================================================
  Arduino Zero to Hero  |  Light-Controlled Bell (Timed Tone)
  Original sketch : Day_9.9.9_Photo-Buzzer_Bell_Sound_Deepseek/Day_9.9.9_Photo-Buzzer_Bell_Sound_Deepseek.ino
  Day / module    : Day 9.9.9
  Stage           : 02-analog-pwm-serial   |   Difficulty: 2/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : tone(freq, duration), map(), LDR, non-latching sound
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Plays a 100 ms tone at a frequency mapped 100–2000 Hz from light level; silence between bursts.
  Pin map         : A0: LDR divider midpoint | 8: Passive buzzer (+)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int lightPin = A0;
int buzzPin = 8;
int lightVal;
int frequency;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  Serial.begin(9600);
  pinMode(lightPin, INPUT);
  pinMode(buzzPin, OUTPUT);
}

// ---------- loop(): runs forever ----------
void loop() {
  lightVal = analogRead(lightPin);
  frequency = map(lightVal, 0, 1023, 100, 2000);  // Adjust min/max frequency
  tone(buzzPin, frequency, 100);  // Play tone for 100ms
  delay(100);  // Adjust delay for responsiveness
  Serial.print("Light: ");
  Serial.print(lightVal);
  Serial.print(" | Freq: ");
  Serial.println(frequency);
}
