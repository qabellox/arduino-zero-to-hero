/*
  ============================================================================
  Arduino Zero to Hero  |  Traffic Light with Three Push Buttons
  Original sketch : Day_1/Day_1.ino
  Day / module    : Day 1
  Stage           : 01-digital-io   |   Difficulty: 1/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : pinMode, digitalWrite, digitalRead, INPUT_PULLUP, if / else
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Three push buttons each control one LED using the Arduino's internal pull-up resistors: pressing a button reads LOW and lights its LED.
  Pin map         : 13: Red LED (anode via 220 Ω) | 9: Yellow LED (anode via 220 Ω) | 3: Blue LED (anode via 220 Ω) | 2: Push button 1 | 4: Push button 2 | 5: Push button 3
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int redPin = 13;
int yellowPin = 9;
int bluePin = 3;

int pushbutton1 = 2;
int pushbutton2 = 4;
int pushbutton3 = 5;

int buttonRead1;
int buttonRead2;
int buttonRead3;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
pinMode(redPin,OUTPUT);
pinMode(yellowPin,OUTPUT);
pinMode(bluePin,OUTPUT);

pinMode(pushbutton1,INPUT_PULLUP);
pinMode(pushbutton2,INPUT_PULLUP);
pinMode(pushbutton3,INPUT_PULLUP);
}

// ---------- loop(): runs forever ----------
void loop() {
buttonRead1 = digitalRead(pushbutton1);
buttonRead2 = digitalRead(pushbutton2);
buttonRead3 = digitalRead(pushbutton3);

  if (buttonRead1 == 0) {
    digitalWrite(redPin, HIGH);
  } else {
    digitalWrite(redPin, LOW);
  }

  if (buttonRead2==0) {
  digitalWrite (yellowPin,HIGH);
  digitalWrite (redPin,LOW);
}
if (buttonRead2==1) {
  digitalWrite (yellowPin,LOW);

}

  if (buttonRead3==0) {
  digitalWrite (bluePin,HIGH);
}
if (buttonRead3==1) {
  digitalWrite (bluePin,LOW);

}

delay(300);
}
