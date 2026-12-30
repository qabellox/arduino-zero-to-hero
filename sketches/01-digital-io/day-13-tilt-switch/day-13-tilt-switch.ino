/*
  ============================================================================
  Arduino Zero to Hero  |  Tilt Sensor LED Indicator
  Original sketch : Day_13_Tilt_Switches_/Day_13_Tilt_Switches_.ino
  Day / module    : Day 13
  Stage           : 01-digital-io   |   Difficulty: 1/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : digital input, INPUT_PULLUP, binary state, conditional output
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Reads a tilt switch on pin 2 and lights a blue LED when tilted (LOW) or a red LED when level (HIGH).
  Pin map         : 2: Tilt switch | 3: Red LED (anode via 220 Ω) | 4: Blue LED (anode via 220 Ω)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int tiltPin = 2;
int tiltVal;
int redPin  = 3;
int bluePin = 4;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  // Set tilt pin as input with pullup resistor
  pinMode(tiltPin, INPUT_PULLUP);

  // Set LED pins as outputs
  pinMode(redPin, OUTPUT);
  pinMode(bluePin, OUTPUT);

  Serial.begin(9600);
}

// ---------- loop(): runs forever ----------
void loop() {
  tiltVal = digitalRead(tiltPin);

  if (tiltVal == 0) {
    digitalWrite(bluePin, HIGH);
    digitalWrite(redPin, LOW);
  }
  if (tiltVal == 1) {
    digitalWrite(redPin, HIGH);
    digitalWrite(bluePin, LOW);
  }

  Serial.println(tiltVal);
  delay(100);  // small delay for readability
}
