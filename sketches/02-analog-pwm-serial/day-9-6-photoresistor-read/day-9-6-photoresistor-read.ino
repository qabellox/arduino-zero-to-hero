/*
  ============================================================================
  Arduino Zero to Hero  |  Reading a Photoresistor (LDR)
  Original sketch : Day_9.6_Photoresistors/Day_9.6_Photoresistors.ino
  Day / module    : Day 9.6
  Stage           : 02-analog-pwm-serial   |   Difficulty: 1/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : voltage divider, LDR, analogRead, serial logging
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Prints the light-dependent voltage divider reading from A0 every 250 ms.
  Pin map         : A0: LDR divider midpoint
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int lightPin = A0;
int lightVal;
int wait = 250;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  // put your setup code here, to run once:
 pinMode (lightPin,INPUT);
 Serial.begin(9600);
}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:
lightVal = analogRead(lightPin);
Serial.println (lightVal);
delay(wait);
}
