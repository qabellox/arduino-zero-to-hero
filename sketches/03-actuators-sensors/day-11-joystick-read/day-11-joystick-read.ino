/*
  ============================================================================
  Arduino Zero to Hero  |  Reading a 2-Axis Joystick
  Original sketch : Day_11_Joystick/Day_11_Joystick.ino
  Day / module    : Day 11
  Stage           : 03-actuators-sensors   |   Difficulty: 1/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : analogRead (2 axes), digitalRead (button), INPUT_PULLUP, serial logging
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Streams the joystick's X and Y analog values plus its press state to Serial Monitor.
  Pin map         : A0: Joystick VRx | A1: Joystick VRy | 2: Joystick SW (button)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int xpin =A0;
int ypin =A1;
int spin= 2;
int xval;
int yval;
int sval;
int buzzTime2 = 4;
int wait = 500;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  // put your setup code here, to run once:
Serial.begin(9600);
pinMode(xpin,INPUT);
pinMode(ypin,INPUT);
pinMode(spin, INPUT_PULLUP);  // internal pull-up, no external resistor needed
}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:
xval = analogRead(xpin);
yval = analogRead(ypin);
sval = digitalRead(spin);
delay(wait);
Serial.print("X Value = ");
Serial.println(xval);
Serial.print("Y Value = ");
Serial.println(yval);
Serial.print("Switch State is  ");
Serial.println(sval);
}
