/*
  ============================================================================
  Arduino Zero to Hero  |  Read a Name from Serial Monitor
  Original sketch : Day_7.3_Writing_Your_Name/Day_7.3_Writing_Your_Name.ino
  Day / module    : Day 7.3
  Stage           : 02-analog-pwm-serial   |   Difficulty: 1/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : Serial.readString, String concatenation, interactive prompts
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Prompts for your name with `Serial.readString()` and replies with a personalised welcome message.
  Pin map         : none
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
String Name;
String msg="What is your name?";
String msg2="Hello, ";
String msg3 = "Welcome to Arduino!";

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  // put your setup code here, to run once:
Serial.begin(9600);
}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:
Serial.println(msg);
while (Serial.available()==0){

}
Name = Serial.readString();
Serial.print(msg2);
Serial.println(Name);
Serial.println(msg3);
}
