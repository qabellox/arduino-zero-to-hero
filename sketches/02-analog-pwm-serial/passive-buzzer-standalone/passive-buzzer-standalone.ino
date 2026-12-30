/*
  ============================================================================
  Arduino Zero to Hero  |  Passive Buzzer Pulse Experiment
  Original sketch : Passive_Buzzer/Passive_Buzzer.ino
  Day / module    : Standalone experiment
  Stage           : 02-analog-pwm-serial   |   Difficulty: 1/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : passive buzzer, asymmetric duty cycle, delayMicroseconds
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  A minimal 1 ms HIGH / 4 ms LOW pulse train on pin 3 — a quick experiment in duty cycle and pitch.
  Pin map         : 3: Passive buzzer (+)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int buzzPin = 3;
int buzzTime = 1;
int buzzTime2 = 4;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  // put your setup code here, to run once:
pinMode(buzzPin,OUTPUT);
}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:
digitalWrite(buzzPin,HIGH);
delay(buzzTime);
digitalWrite(buzzPin,LOW);
delay(buzzTime2);  // You can use delayMicroseconds instead for higher frequencies:
}
