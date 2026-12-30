/*
  ============================================================================
  Arduino Zero to Hero  |  Light-Controlled Buzzer Pulse
  Original sketch : Day_9.8_Photoresistor_with_Buzzer/Day_9.8_Photoresistor_with_Buzzer.ino
  Day / module    : Day 9.8
  Stage           : 02-analog-pwm-serial   |   Difficulty: 2/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : LDR, linear mapping, passive buzzer, unsigned delay safety
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Turns the light level into a buzzer pulse duration using a linear equation; brighter light shortens the gaps.
  Pin map         : A0: LDR divider midpoint | 8: Passive buzzer (+)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int lightPin = A0;
int buzzPin = 8;
int lightVal;
int delayT;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  // put your setup code here, to run once:
Serial.begin(9600);
pinMode(lightPin,INPUT);
pinMode(buzzPin,OUTPUT);
}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:
lightVal = analogRead (lightPin);
Serial.println(lightVal);
delayT = (9./550.)*lightVal-(9.*200./550.)+1. ;
delayT = constrain(delayT, 1, 1000);  // delay() takes unsigned long: never pass a negative value
  digitalWrite(buzzPin, HIGH);
delay (delayT);
digitalWrite(buzzPin,LOW);
delay (delayT);

}
