/*
  ============================================================================
  Arduino Zero to Hero  |  Joystick 4-Direction LED + Button Tone
  Original sketch : Day_12_Joystick_with_LED/Day_12_Joystick_with_LED.ino
  Day / module    : Day 12
  Stage           : 03-actuators-sensors   |   Difficulty: 3/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : threshold/decade band, if / else if, tone() with duration, noTone()
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Threshold detection on joystick X/Y lights left/right/up/down LEDs; pressing the stick plays a 2000 Hz beep via `tone()`.
  Pin map         : A0: Joystick VRx | A1: Joystick VRy | 2: Joystick SW | 13: Red LED (down) | 10: Yellow LED (up) | 9: Blue LED (left) | 12: Green LED (right) | 3: Passive buzzer (+)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int redPin = 13;
int yellowPin = 10;
int bluePin = 9;
int greenPin = 12;
int buzzPin = 3;
int buzzTime2 = 200;

int xpin = A0;
int ypin = A1;
int spin = 2;
int xval;
int yval;
int sval;
int wait = 100;  // Reduced delay for better responsiveness

// Thresholds (adjust based on your joystick)
const int X_MIN_THRESHOLD = 50;    // If xval < 50, consider it "0"
const int X_MAX_THRESHOLD = 1000;  // If xval > 1000, consider it "1023"
const int Y_MIN_THRESHOLD = 50;    // If yval < 50, consider it "0"
const int Y_MAX_THRESHOLD = 1000;  // If yval > 1000, consider it "1023"

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  pinMode(redPin, OUTPUT);
  pinMode(yellowPin, OUTPUT);
  pinMode(bluePin, OUTPUT);
  pinMode(greenPin, OUTPUT);
  pinMode(buzzPin,OUTPUT);

  Serial.begin(9600);
  pinMode(xpin, INPUT);
  pinMode(ypin, INPUT);
  pinMode(spin, INPUT_PULLUP);  // Use internal pull-up resistor
}

// ---------- loop(): runs forever ----------
void loop() {
  xval = analogRead(xpin);
  yval = analogRead(ypin);
  sval = digitalRead(spin);

  // Debugging (check Serial Monitor)
  Serial.print("X: "); Serial.print(xval);
  Serial.print(" | Y: "); Serial.println(yval);

  // X-Axis Control (Left/Right)
  if (xval > X_MAX_THRESHOLD) {  // Far right (~1023)
    digitalWrite(greenPin, HIGH);
    digitalWrite(bluePin, LOW);
  }
  else if (xval < X_MIN_THRESHOLD) {  // Far left (~0)
    digitalWrite(bluePin, HIGH);
    digitalWrite(greenPin, LOW);
  }
  else {  // Centered (turn both off)
    digitalWrite(greenPin, LOW);
    digitalWrite(bluePin, LOW);
  }

  // Y-Axis Control (Up/Down)
  if (yval > Y_MAX_THRESHOLD) {  // Far up (~1023)
    digitalWrite(yellowPin, HIGH);
    digitalWrite(redPin, LOW);
  }
  else if (yval < Y_MIN_THRESHOLD) {  // Far down (~0)
    digitalWrite(redPin, HIGH);
    digitalWrite(yellowPin, LOW);
  }
  else {  // Centered (turn both off)
    digitalWrite(redPin, LOW);
    digitalWrite(yellowPin, LOW);
  }

  delay(wait);
  if (sval == 0){
    tone(buzzPin, 2000, buzzTime2); // Use tone() for passive buzzer
    delay(buzzTime2);
  }
  else {
    noTone(buzzPin);
  }
  delay (wait);
}
