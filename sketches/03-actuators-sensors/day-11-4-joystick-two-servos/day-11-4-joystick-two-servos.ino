/*
  ============================================================================
  Arduino Zero to Hero  |  2-Axis Joystick Pan-Tilt with Buzzer
  Original sketch : Day_11.4_Joystick_with_Servos/Day_11.4_Joystick_with_Servos.ino
  Day / module    : Day 11.4
  Stage           : 03-actuators-sensors   |   Difficulty: 3/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : two servos, 2-axis analog mapping, INPUT_PULLUP, digital buzzer
  Libraries       : Servo (built-in)
  ----------------------------------------------------------------------------
  Maps joystick X and Y independently to two servos (pan/tilt) and sounds a buzzer when the joystick button is pressed.
  Pin map         : A0: Joystick VRx → Servo 1 | A1: Joystick VRy → Servo 2 | 2: Joystick SW | 9: Servo 1 signal (X-axis) | 10: Servo 2 signal (Y-axis) | 3: Buzzer (+)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
#include <Servo.h>
int servoPin1 = 9;   // Servo 1 (X-axis)
int servoPin2 = 10;  // Servo 2 (Y-axis)
int WVx;
int WVy;
int buzzPin = 3;

int xpin = A0;  // Joystick X
int ypin = A1;  // Joystick Y
int spin = 2;   // Button
int xval;
int yval;
int sval;

Servo myServo1;
Servo myServo2;

int wait = 500;  // Reduced delay for smoother response

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  Serial.begin(9600);
  pinMode(xpin, INPUT);
  pinMode(ypin, INPUT);
  pinMode(spin, INPUT_PULLUP);  // Better for buttons
  pinMode(buzzPin, OUTPUT);

  myServo1.attach(servoPin1);
  myServo2.attach(servoPin2);
}

// ---------- loop(): runs forever ----------
void loop() {
  // Read joystick
  xval = analogRead(xpin);
  yval = analogRead(ypin);
  sval = digitalRead(spin);

  // Map analog input (0-1023) to servo angle (0-180)
  WVx = (180./1023.)*xval;
  WVy = (180./1023.)*yval;

  // Write to servos (CORRECTED: Now controls both independently)
  myServo1.write(WVx);  // X-axis → Servo 1
  myServo2.write(WVy);  // Y-axis → Servo 2

  delay(wait);  // Small delay for stability
if (sval == 0) {
  digitalWrite(buzzPin,HIGH);
}
  else {
   digitalWrite(buzzPin,LOW);
  }

}
