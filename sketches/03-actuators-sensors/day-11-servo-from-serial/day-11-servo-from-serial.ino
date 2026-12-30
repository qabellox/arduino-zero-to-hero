/*
  ============================================================================
  Arduino Zero to Hero  |  Serial-Controlled Servo Angle
  Original sketch : Day_11_Servos/Day_11_Servos.ino
  Day / module    : Day 11
  Stage           : 03-actuators-sensors   |   Difficulty: 2/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : Servo library, attach/write, Serial.parseInt, blocking input wait
  Libraries       : Servo (built-in)
  ----------------------------------------------------------------------------
  Type an angle (0–180) in Serial Monitor to position a hobby servo on pin 9.
  Pin map         : 9: Servo signal (orange/yellow) | 5 V / GND: Common ground
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
#include <Servo.h>
int servoPin = 9;
int servoPos = 0;
Servo myServo;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  // put your setup code here, to run once:
Serial.begin(9600);
myServo.attach(servoPin);
}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:
Serial.println("What Angle for the Servo?");
while (Serial.available() == 0) {
    // wait for the user to type an angle
  }
  servoPos = constrain(Serial.parseInt(), 0, 180);  // keep the command inside servo travel
  myServo.write(servoPos);

}
