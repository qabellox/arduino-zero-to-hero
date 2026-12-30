/*
  ============================================================================
  Arduino Zero to Hero  |  For-Loop LED Blink Patterns
  Original sketch : Day_6_Loops/Day_6_Loops.ino
  Day / module    : Day 6
  Stage           : 02-analog-pwm-serial   |   Difficulty: 1/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : for loop, nested timing, digitalWrite, delay
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Uses two `for` loops to blink a yellow LED 3 times, then a red LED 5 times, forever.
  Pin map         : 9: Red LED (anode via 220 Ω) | 6: Yellow LED (anode via 220 Ω)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int redPin = 9;
int yellowPin = 6;
int wait = 750;
int yellowBlink = 3;
int redBlink = 5;
int j;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  // put your setup code here, to run once:
pinMode(redPin,OUTPUT);
pinMode(yellowPin,OUTPUT);

}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:

for(j=1;j<=yellowBlink;j=j+1){

digitalWrite(yellowPin,HIGH);
delay(wait);
digitalWrite(yellowPin,LOW);
delay(wait);
}

for(j=1;j<=redBlink;j=j+1){
digitalWrite(redPin,HIGH);
delay(wait);
digitalWrite(redPin,LOW);
delay(wait);

}
}
