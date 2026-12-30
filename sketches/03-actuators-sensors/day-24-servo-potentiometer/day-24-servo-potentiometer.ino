/*
  ============================================================================
  Arduino Zero to Hero  |  Potentiometer-Controlled Servo
  Original sketch : Day_24_Servo_With_Potentiometer/Day_24_Servo_With_Potentiometer.ino
  Day / module    : Day 24
  Stage           : 03-actuators-sensors   |   Difficulty: 2/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : Servo.write, analogRead, reverse linear mapping, constrain
  Libraries       : Servo (built-in)
  ----------------------------------------------------------------------------
  Turns a potentiometer to sweep a servo smoothly; the mapping is reversed (0 V → 180°, 5 V → 0°).
  Pin map         : A0: Potentiometer wiper | 11: Servo signal
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
#include <Servo.h>
int servoPin = 11;
Servo myServo;
int servoAngle;
int potPin = A0;
float potVal;
int dt = 15;
// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  // put your setup code here, to run once:
  Serial.begin(9600);
  myServo.attach(servoPin);
  pinMode(potPin,INPUT);
}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:
  potVal = analogRead(potPin);
  servoAngle = constrain((int)((-180.0 / 1023.0) * potVal + 180.0), 0, 180);
  myServo.write(servoAngle);
  delay(dt);
}
