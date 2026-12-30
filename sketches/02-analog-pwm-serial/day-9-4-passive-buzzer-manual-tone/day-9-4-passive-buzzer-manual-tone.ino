/*
  ============================================================================
  Arduino Zero to Hero  |  Manual Square-Wave Pitch with Potentiometer
  Original sketch : Day_9.4_Passive_Buzzer_with_Potentiometer/Day_9.4_Passive_Buzzer_with_Potentiometer.ino
  Day / module    : Day 9.4
  Stage           : 02-analog-pwm-serial   |   Difficulty: 2/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : delayMicroseconds, frequency from half-period, passive buzzer, analog scaling
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Builds a square wave in software: maps A0 to a half-period 60–10000 µs and flips the passive buzzer pin each half-period.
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
  // put your setup code here, to run once:
pinMode(buzzPin,OUTPUT);
pinMode(potPin,INPUT);
}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:
potVal= analogRead(potPin);
toneVal = (9940./1023.)*potVal + 60;
digitalWrite(buzzPin,HIGH);
delayMicroseconds(toneVal);
digitalWrite(buzzPin,LOW);
delayMicroseconds(toneVal);

}
