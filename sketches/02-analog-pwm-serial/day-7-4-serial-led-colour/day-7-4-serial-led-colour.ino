/*
  ============================================================================
  Arduino Zero to Hero  |  Pick an LED Colour by Serial Command
  Original sketch : Day_7.4_LED_and_Serial_Monitor/Day_7.4_LED_and_Serial_Monitor.ino
  Day / module    : Day 7.4
  Stage           : 02-analog-pwm-serial   |   Difficulty: 2/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : String.trim, if / else if chain, case-insensitive comparison, digitalWrite
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Type 'Red', 'Blue' or 'Yellow' in Serial Monitor to light the matching LED and turn the others off.
  Pin map         : 2: Red LED (anode via 220 Ω) | 7: Blue LED (anode via 220 Ω) | 12: Yellow LED (anode via 220 Ω)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int redPin = 2;
int bluePin = 7;
int yellowPin = 12;
String msg = "Please enter the Colour of the LED (Red,Blue,Yellow)";
String msg2 = "Please Try Again";
String pinColour;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  Serial.begin(9600);
  pinMode(redPin, OUTPUT);
  pinMode(bluePin, OUTPUT);
  pinMode(yellowPin, OUTPUT);
}

// ---------- loop(): runs forever ----------
void loop() {
  Serial.println(msg);
  while (Serial.available() == 0) {
    // wait for input
  }

  pinColour = Serial.readString();
  pinColour.trim(); // Remove whitespace and newline characters

  if (pinColour == "Red" || pinColour == "red") {
    digitalWrite(redPin, HIGH);
    digitalWrite(bluePin, LOW);
    digitalWrite(yellowPin, LOW);
  }
  else if (pinColour == "Blue" || pinColour == "blue") {
    digitalWrite(redPin, LOW);
    digitalWrite(bluePin, HIGH);
    digitalWrite(yellowPin, LOW);
  }
  else if (pinColour == "Yellow" || pinColour == "yellow") {
    digitalWrite(redPin, LOW);
    digitalWrite(bluePin, LOW);
    digitalWrite(yellowPin, HIGH);
  }
  else {
    Serial.println(msg2);
  }
}
