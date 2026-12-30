/*
  ============================================================================
  Arduino Zero to Hero  |  For Loop Counter on Serial Monitor
  Original sketch : Day_6.1_For Loops/Day_6.1_For Loops.ino
  Day / module    : Day 6.1
  Stage           : 02-analog-pwm-serial   |   Difficulty: 1/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : for loop, loop variable, Serial.println
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Counts from 1 to 10 on the Serial Monitor using a `for` loop, then prints a blank line and repeats.
  Pin map         : none
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int j;
int wait=500;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  // put your setup code here, to run once:
Serial.begin(9600);

}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:
for(j=1; j<=10; j=j+1){
  Serial.println(j);
  delay(wait);
}
  Serial.println();
}
