/*
  ============================================================================
  Arduino Zero to Hero  |  Light-Tracking Servo (Sun Tracker)
  Original sketch : Day_11.2_Servos_with_Photoresistor/Day_11.2_Servos_with_Photoresistor.ino
  Day / module    : Day 11.2
  Stage           : 03-actuators-sensors   |   Difficulty: 2/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : map analog → angle, Servo.write, LDR, proportional control
  Libraries       : Servo (built-in)
  ----------------------------------------------------------------------------
  Maps the LDR's light reading (0–1023) proportionally onto a servo angle (0–180°), like a simple sun tracker.
  Pin map         : A0: LDR divider midpoint | 9: Servo signal
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
#include <Servo.h>
int servoPin = 9;
int servoPos;
Servo myServo;
int lightPin = A0;
int lightVal;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  // put your setup code here, to run once:
Serial.begin(9600);
pinMode (lightPin,INPUT);
myServo.attach (servoPin);
myServo.write(0);
}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:

lightVal = analogRead(lightPin);
servoPos= (180./1023.)*lightVal ;
myServo.write(servoPos);
Serial.print("Light: ");
Serial.print(lightVal);
Serial.print(" | Servo Angle: ");
Serial.println(servoPos);
delay (1000);
}
