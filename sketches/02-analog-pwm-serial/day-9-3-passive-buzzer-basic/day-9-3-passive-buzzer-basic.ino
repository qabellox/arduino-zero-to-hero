/*
  ============================================================================
  Arduino Zero to Hero  |  Passive Buzzer First Beep
  Original sketch : Day 9.3 Passive_Buzzer/Passive_Buzzer.ino
  Day / module    : Day 9.3
  Stage           : 02-analog-pwm-serial   |   Difficulty: 1/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : passive buzzer, square wave, delayMicroseconds vs delay
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Generates a 100 Hz square wave on a passive buzzer by alternating HIGH/LOW with 5 ms delays.
  Pin map         : 8: Passive buzzer (+)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int buzzPin = 8;
int buzzTime = 1;
int buzzTime2 = 5;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  // put your setup code here, to run once:
pinMode(buzzPin,OUTPUT);
}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:
digitalWrite(buzzPin,HIGH);
delay(buzzTime2);
digitalWrite(buzzPin,LOW);
delay(buzzTime2);
}
