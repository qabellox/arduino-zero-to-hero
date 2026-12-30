/*
  ============================================================================
  Arduino Zero to Hero  |  Button Without an External Resistor (INPUT_PULLUP)
  Original sketch : Push_Buttons_without_Resistor/Push_Buttons_without_Resistor.ino
  Day / module    : Standalone experiment
  Stage           : 01-digital-io   |   Difficulty: 1/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : floating input, internal pull-up, active-low wiring
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Demonstrates reading a button wired with just two wires by enabling the AVR internal pull-up resistor; prints the active-low state.
  Pin map         : 2: Push button
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int buttonPin = 2;
int buttonValue;
int wait = 500;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  // put your setup code here, to run once:
Serial.begin(9600);
pinMode(buttonPin, INPUT_PULLUP);  // internal pull-up replaces the external resistor
}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:
buttonValue = digitalRead (buttonPin);
Serial.print("Your Button is ");
Serial.println(buttonValue);
delay(wait);
}
