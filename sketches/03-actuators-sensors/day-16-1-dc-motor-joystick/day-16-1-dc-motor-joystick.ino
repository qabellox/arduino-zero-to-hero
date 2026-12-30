/*
  ============================================================================
  Arduino Zero to Hero  |  Joystick Speed & Direction DC Motor
  Original sketch : Day_16_DC_Motor_with_Joystick/Day_16_DC_Motor_with_Joystick.ino
  Day / module    : Day 16
  Stage           : 03-actuators-sensors   |   Difficulty: 3/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : analog dead band, proportional PWM, joystick Y-axis, H-bridge
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Uses joystick Y-axis (A1) for proportional speed and direction: <320 forward, >350 reverse, 320–350 stop.
  Pin map         : A1: Joystick VRy | 5: Driver EN / PWM | 4: Driver IN1 | 3: Driver IN2
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int speedPin = 5;
int dir1 = 4;
int dir2 = 3;
int Speed = 255;
int jpin = A1;
int jval;
int wait = 500;
// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  // put your setup code here, to run once:
pinMode (speedPin,OUTPUT);
pinMode (dir1,OUTPUT);
pinMode (dir2,OUTPUT);
pinMode (jpin,INPUT);
Serial.begin(9600);
}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:
jval = analogRead(jpin);

if (jval < 320) {

digitalWrite(dir1,HIGH);
digitalWrite(dir2,LOW);
analogWrite(speedPin, -255 * jval / 512 + 255);
}
if (jval > 350) {

digitalWrite(dir1,LOW);
digitalWrite(dir2,HIGH);
analogWrite(speedPin, 255 * jval / 512 - 255);

}

if (jval >= 320 && jval <=350){
  analogWrite(speedPin, 0);
}

Serial.println(jval);
delay(wait);
}
