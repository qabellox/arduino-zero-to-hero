/*
  ============================================================================
  Arduino Zero to Hero  |  PWM Dimmable LED with a Potentiometer
  Original sketch : Day_5_Dimmable_LED/Day_5_Dimmable_LED.ino
  Day / module    : Day 5
  Stage           : 02-analog-pwm-serial   |   Difficulty: 1/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : PWM, analogWrite, scaling 1023 → 255, analogRead
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Maps the potentiometer's 0–1023 reading onto PWM 0–255 to dim a red LED smoothly.
  Pin map         : A0: Potentiometer wiper | 9: Red LED (anode via 220 Ω)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int potPin = A0;
int redPin = 9;
float pinVal;
float potVal;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  Serial.begin(9600);
  pinMode(potPin, INPUT);
  pinMode(redPin, OUTPUT);          // the PWM pin is an output even before the first analogWrite
}

// ---------- loop(): runs forever ----------
void loop() {
  potVal = analogRead(potPin);            // 0 .. 1023
  pinVal = (255. / 1023.) * potVal;       // 0 .. 255, the range analogWrite() accepts
  analogWrite(redPin, pinVal);
  Serial.println(pinVal);
  delay(1000);                            // one reading per second keeps the monitor readable
}
