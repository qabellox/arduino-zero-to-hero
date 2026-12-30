/*
  ============================================================================
  Arduino Zero to Hero  |  Two-Speed Active Buzzer Pulses
  Original sketch : Day_9.3_Changing_Tone_of_Active_Buzzer/Day_9.3_Changing_Tone_of_Active_Buzzer.ino
  Day / module    : Day 9.3
  Stage           : 02-analog-pwm-serial   |   Difficulty: 2/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : active buzzer, for loop, pulse rate, delay
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Alternates 100 fast pulses (1 ms) and 100 slower pulses (2 ms) on an active buzzer to vary the click/pulse rate.
  Pin map         : 8: Active buzzer (+)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int buzzPin = 8;
int wait1 = 1;
int wait2 = 2;
int x;
// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  // put your setup code here, to run once:
pinMode (buzzPin,OUTPUT);
}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:
for (x=1;x<=100;x=x+1){
  digitalWrite(buzzPin,HIGH);
  delay(wait1);
  digitalWrite(buzzPin,LOW);
  delay(wait1);
}
for (x=1; x<=100;x=x+1) {
 digitalWrite(buzzPin,HIGH);
  delay(wait2);
  digitalWrite(buzzPin,LOW);
  delay(wait2);
}
}
