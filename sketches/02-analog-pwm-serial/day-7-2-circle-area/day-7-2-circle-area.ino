/*
  ============================================================================
  Arduino Zero to Hero  |  Circle Area Calculator over Serial
  Original sketch : Day_7.2_Area_of_Circle_on_Serial_Monitor/Day_7.2_Area_of_Circle_on_Serial_Monitor.ino
  Day / module    : Day 7.2
  Stage           : 02-analog-pwm-serial   |   Difficulty: 1/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : Serial.parseFloat, float arithmetic, String messages
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Reads a radius from Serial Monitor and prints π × r² using float arithmetic.
  Pin map         : none
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
 int radius;
 String(msg)="Enter the Radius of Your Circle";
 String(msg2)="The Area of Your Cirlce is ";
 float pi = 3.14;
 float area;
 String esc = "----------------------";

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
radius=Serial.parseFloat();
area = pi*radius*radius;
Serial.print(msg2);
Serial.println(area);
Serial.println(esc);
}
