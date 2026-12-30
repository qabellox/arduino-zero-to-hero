/*
  ============================================================================
  Arduino Zero to Hero  |  PIR Motion Intruder Alarm
  Original sketch : Day_31_PIR_Motion_Sensor/Day_31_PIR_Motion_Sensor.ino
  Day / module    : Day 31
  Stage           : 03-actuators-sensors   |   Difficulty: 2/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : PIR sensor, digital input, function decomposition, alarm output
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Monitors a PIR sensor on pin 2; when motion is detected it prints 'Intruder Detected' and sounds the buzzer on pin 3.
  Pin map         : 2: PIR OUT | 3: Buzzer (+)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int motPin = 2;
int buzzPin = 3;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  Serial.begin(9600);
  pinMode(motPin, INPUT);   // Set motion pin as INPUT
  pinMode(buzzPin, OUTPUT); // Set buzzer pin as OUTPUT
}

// ---------- loop(): runs forever ----------
void loop() {
  int motVal; // Declare the variable
  motVal = getMotion(motPin); // Fixed the typo (capital V)
  motionResult(motVal); // Fixed the function call (no "int")
}

int getMotion(int motPin) { // Added the data type 'int' for the parameter
  int motion;
  motion = digitalRead(motPin);
  return motion;
}

void motionResult(int motVal) { // Added the data type 'int' for the parameter
  if (motVal == HIGH) {
    Serial.println("Intruder Detected");
    tone(buzzPin, 1000);
  } else {
    Serial.println("Monitoring......Area Clear");
    noTone(buzzPin);
  }
  delay(100);
}
