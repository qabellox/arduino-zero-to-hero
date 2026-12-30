/*
  ============================================================================
  Arduino Zero to Hero  |  Push Button as a Toggle Switch (Edge Detection)
  Original sketch : Day_10.1_PushButton_as_a_Toggle_Switch/Day_10.1_PushButton_as_a_Toggle_Switch.ino
  Day / module    : Day 10.1
  Stage           : 01-digital-io   |   Difficulty: 2/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : edge detection, state memory, debounce delay, INPUT_PULLUP, toggle latch
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Detects a button release (LOW→HIGH transition) by remembering the previous reading, toggling the LED ON/OFF like a light switch.
  Pin map         : 2: Push button | 8: Red LED (anode via 220 Ω)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int LEDState = 0;
int redPin = 8;
int buttonPin = 2;
int buttonNew;
int buttonOld = 1;
int wait = 100;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  // put your setup code here, to run once:
Serial.begin(9600);
pinMode(redPin,OUTPUT);
pinMode(buttonPin, INPUT_PULLUP);  // internal pull-up: unpressed = HIGH, pressed = LOW

}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:
buttonNew = digitalRead(buttonPin);

if (buttonOld ==0 && buttonNew ==1) {
  if (LEDState == 0) {
    digitalWrite (redPin,HIGH);
    LEDState = 1;
  }

else{
  digitalWrite(redPin,LOW);
  LEDState = 0;
}

}
buttonOld = buttonNew;
delay (wait);
}
