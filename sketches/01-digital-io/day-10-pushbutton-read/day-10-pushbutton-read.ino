/*
  ============================================================================
  Arduino Zero to Hero  |  Reading a Push Button over Serial
  Original sketch : Day_10_Pushbuttons_with_LED/Day_10_Pushbuttons_with_LED.ino
  Day / module    : Day 10
  Stage           : 01-digital-io   |   Difficulty: 1/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : digitalRead, Serial.begin, Serial.println, INPUT vs pull-down resistor
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Reads a digital button every 500 ms, prints 0/1 to Serial Monitor and mirrors the state on an LED.
  Pin map         : 2: Push button signal | 8: LED (anode via 220 Ω)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int redPin = 8;
int buttonPin = 2;
int buttonRead;
int wait = 500;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  // put your setup code here, to run once:
Serial.begin(9600);
pinMode(buttonPin,INPUT);
pinMode(redPin,OUTPUT);
}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:
buttonRead =  digitalRead(buttonPin);
Serial.println(buttonRead);

if (buttonRead==1) {
  digitalWrite (redPin,HIGH);
}
if (buttonRead==0) {
  digitalWrite (redPin,LOW);

}
delay(wait);

}
