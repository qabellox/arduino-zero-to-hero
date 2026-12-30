/*
  ============================================================================
  Arduino Zero to Hero  |  Light-Activated RGB Night Light
  Original sketch : Day_9.7_Photoresistors_with_RGB_LED/Day_9.7_Photoresistors_with_RGB_LED.ino
  Day / module    : Day 9.7
  Stage           : 02-analog-pwm-serial   |   Difficulty: 2/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : LDR threshold, RGB PWM, if / else if
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Turns an RGB LED green when light reading > 200, red when darker — a light-level indicator.
  Pin map         : A0: LDR divider midpoint | 11: RGB red anode (via 220 Ω) | 9: RGB green anode (via 220 Ω) | 10: RGB blue anode (via 220 Ω)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int redPin = 11;   // pin 8 is NOT PWM-capable on the UNO — red needs a ~ PWM pin (3/5/6/9/10/11)
int greenPin = 9;
int bluePin = 10;
int lightPin = A0;
int lightVal;
int wait = 250;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  // put your setup code here, to run once:
Serial.begin(9600);
pinMode(redPin,OUTPUT);    // 11 is PWM-capable on the UNO
pinMode(greenPin,OUTPUT);
pinMode(bluePin,OUTPUT);
pinMode(lightPin,INPUT);
}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:
lightVal= analogRead(lightPin);
Serial.println(lightVal);
if (lightVal >= 200) {
  analogWrite(redPin,0);
  analogWrite(greenPin,255);
  analogWrite(bluePin,0);
}
 else {
  analogWrite(redPin,255);
  analogWrite(greenPin,0);
  analogWrite(bluePin,0);
 }

 delay (wait);
}
