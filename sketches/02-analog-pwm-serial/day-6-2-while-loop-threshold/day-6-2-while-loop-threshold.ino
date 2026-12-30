/*
  ============================================================================
  Arduino Zero to Hero  |  While Loop Light Gate with Potentiometer
  Original sketch : Day_6.2_While_Loop/Day_6.2_While_Loop.ino
  Day / module    : Day 6.2
  Stage           : 02-analog-pwm-serial   |   Difficulty: 2/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : while loop, blocking loop, analog threshold, real-time sampling
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Holds the red LED ON inside a `while` loop as long as the potentiometer reads above 1000; turns it off once below.
  Pin map         : A0: Potentiometer wiper | 7: Red LED (anode via 220 Ω)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int potVal;
int wait=100;
int potPin=A0;
int redPin=7;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  // put your setup code here, to run once:
Serial.begin(9600);
pinMode(potPin,INPUT);
pinMode(redPin,OUTPUT);

}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:
potVal=analogRead(potPin);
Serial.println(potVal);
delay(wait);

while (potVal>1000){
 digitalWrite(redPin,HIGH);
 potVal=analogRead(potPin);
 Serial.println(potVal);
 delay(wait);
}
digitalWrite(redPin,LOW);
}
