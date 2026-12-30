/*
  ============================================================================
  Arduino Zero to Hero  |  28BYJ-48 Stepper One Revolution per Press
  Original sketch : Day_14_Stepper_Motors/Day_14_Stepper_Motors.ino
  Day / module    : Day 14
  Stage           : 03-actuators-sensors   |   Difficulty: 2/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : Stepper library, steps per revolution, half-stepping, INPUT_PULLUP
  Libraries       : Stepper (built-in)
  ----------------------------------------------------------------------------
  Drives a 28BYJ-48 stepper one full revolution forward when the button is held and one revolution backward when released.
  Pin map         : 8: ULN2003 IN1 | 9: ULN2003 IN2 | 10: ULN2003 IN3 | 11: ULN2003 IN4 | 2: Push button
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
#include <Stepper.h>
int spr = 2048;
Stepper myStepper(spr, 8,9,10,11);
int motSpeed = 10;
int wait = 500;
int buttonPin =2;
int buttonVal;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  // put your setup code here, to run once:
Serial.begin(9600);
myStepper.setSpeed(motSpeed);
pinMode(buttonPin,INPUT_PULLUP);
}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:

buttonVal = digitalRead(buttonPin);
if (buttonVal == 0) {
  myStepper.step(spr);
}
else {
  myStepper.step(-spr);
}
delay(wait);

}
