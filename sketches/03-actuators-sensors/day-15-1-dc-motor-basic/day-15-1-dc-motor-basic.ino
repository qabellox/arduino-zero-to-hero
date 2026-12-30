/*
  ============================================================================
  Arduino Zero to Hero  |  DC Motor Forward at Full Speed
  Original sketch : Day_15__DC_Motor/Day_15__DC_Motor.ino
  Day / module    : Day 15
  Stage           : 03-actuators-sensors   |   Difficulty: 1/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : H-bridge direction pins, PWM speed pin, motor driver
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Minimum DC motor demo: dir1 HIGH, dir2 LOW, speed pin HIGH → motor spins forward at full speed.
  Pin map         : 5: Driver EN / PWM speed | 4: Driver IN1 (dir1) | 3: Driver IN2 (dir2)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int speedPin = 5;
int dir1 = 4;
int dir2 = 3;
int Speed = 255;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  // put your setup code here, to run once:
pinMode (speedPin,OUTPUT);
pinMode (dir1,OUTPUT);
pinMode (dir2,OUTPUT);
Serial.begin(9600);
}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:
digitalWrite(dir1,HIGH);
digitalWrite(dir2,LOW);
analogWrite(speedPin, Speed);  // PWM speed control (0-255)

}
