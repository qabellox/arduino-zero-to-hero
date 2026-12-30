/*
  ============================================================================
  Arduino Zero to Hero  |  Blink LED N Times from Serial Input
  Original sketch : Day_7_Reading_Numbers_From_Serial_Monitor/Day_7_Reading_Numbers_From_Serial_Monitor.ino
  Day / module    : Day 7
  Stage           : 02-analog-pwm-serial   |   Difficulty: 1/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : Serial.parseInt, blocking wait for input, for loop
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Asks the user how many times to blink an LED, reads an integer with `Serial.parseInt()`, then blinks that many times.
  Pin map         : 12: Red LED (anode via 220 Ω)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int numBlink;
String msg="How Many Times Do You Want The LED to Blink?";
int x;
int bt= 500;
int redPin=12;
int wait = 500;
// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  // put your setup code here, to run once:
Serial.begin(9600  );
pinMode(redPin,OUTPUT);
}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:
Serial.println(msg);
while (Serial.available()==0){

}
numBlink= Serial.parseInt();
for (x=1;x<=numBlink;x=x+1){
 digitalWrite(redPin,HIGH);
 delay (wait);
 digitalWrite(redPin,LOW);
 delay (wait);
}
}
