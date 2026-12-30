/*
  ============================================================================
  Arduino Zero to Hero  |  4-Button Stepper Quarter/Half Turn
  Original sketch : Day_33_Stepper_Motor/Day_33_Stepper_Motor.ino
  Day / module    : Day 33
  Stage           : 03-actuators-sensors   |   Difficulty: 3/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : Stepper.step, quarter/half revolution, 4-button control, INPUT_PULLUP
  Libraries       : Stepper (built-in)
  ----------------------------------------------------------------------------
  Four buttons command +¼ turn, +½ turn, −¼ turn and −½ turn on a 28BYJ-48 stepper motor.
  Pin map         : 2: ULN2003 IN1 | 3: ULN2003 IN2 | 4: ULN2003 IN3 | 5: ULN2003 IN4 | 11: Button: +¼ turn | 10: Button: +½ turn | 9: Button: −¼ turn | 8: Button: −½ turn
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
#include<Stepper.h>
const int stepsPerRev = 2048;  // 28BYJ-48 in half-step mode
int speed = 15;

Stepper stepper(stepsPerRev, 2, 3, 4, 5);

int but1 = 11;
int but2 = 10;
int but3 = 9;
int but4 = 8;

int val1;
int val2;
int val3;
int val4;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  // put your setup code here, to run once:
pinMode(but1,INPUT_PULLUP);
pinMode(but2,INPUT_PULLUP);
pinMode(but3,INPUT_PULLUP);
pinMode(but4, INPUT_PULLUP);
  stepper.setSpeed(speed);  // speed only needs to be set once
}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:

val1 = digitalRead(but1);
val2 = digitalRead(but2);
val3 = digitalRead(but3);
val4 = digitalRead(but4);

if (val1 == 0){
  stepper.step(stepsPerRev / 4);
  delay(500);
}

if (val2 == 0){
  stepper.step(stepsPerRev / 2);
  delay(500);
}

if (val3 == 0){
  stepper.step(-stepsPerRev / 4);
  delay(500);
}

if (val4 == 0){
  stepper.step(-stepsPerRev / 2);
  delay(500);
}
}
