/*
  ============================================================================
  Arduino Zero to Hero  |  Dimmable LED Split into Functions
  Original sketch : Day_30_Dimmable_LED_With_Functions/Day_30_Dimmable_LED_With_Functions.ino
  Day / module    : Day 30
  Stage           : 02-analog-pwm-serial   |   Difficulty: 2/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : function decomposition, parameters, return values, map(), separation of concerns
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Refactors the classic potentiometer dimmer into three single-purpose functions: readPot(), findBright(), emitLight().
  Pin map         : A0: Potentiometer wiper | 9: Red LED (anode via 220 Ω)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int redPin = 9;
int potPin = A0;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  Serial.begin(9600);
  pinMode(redPin, OUTPUT);          // declared once, in the one place that configures the board
}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:
  int potVal;
  int brightVal;
  potVal = readPot(potPin);
  brightVal = findBright(potVal);
  emitLight(brightVal);
}
int readPot(int potPin) {
  int rv;
  rv = analogRead(potPin);
  Serial.println(rv);
  return rv;
}
int findBright(int potVal) {
  int bv;
  bv = map(potVal, 0, 1023, 0, 255);
  return bv;
}
void emitLight(int brightVal){
  analogWrite(redPin,brightVal);
}
