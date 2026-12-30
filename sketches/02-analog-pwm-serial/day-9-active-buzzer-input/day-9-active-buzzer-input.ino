/*
  ============================================================================
  Arduino Zero to Hero  |  Serial-Triggered Active Buzzer
  Original sketch : Day_9_ Active Buzzer/Day_9_Buzzer.ino
  Day / module    : Day 9
  Stage           : 02-analog-pwm-serial   |   Difficulty: 1/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : active vs passive buzzer, Serial.parseInt, threshold if
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Type a number greater than 10 in Serial Monitor to drive an active buzzer HIGH for 2 seconds.
  Pin map         : 8: Active buzzer (+)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/

int myNumb;
int buzzPin=8;
String msg = "Please input your number";
int wait = 2000;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  // put your setup code here, to run once:
Serial.begin(9600);
pinMode(buzzPin,OUTPUT);
}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:
Serial.println(msg);
while (Serial.available()==0) {
}
myNumb = Serial.parseInt();
if (myNumb>10) {
  digitalWrite(buzzPin,HIGH);
  delay(wait);
  digitalWrite(buzzPin,LOW);
}
}
