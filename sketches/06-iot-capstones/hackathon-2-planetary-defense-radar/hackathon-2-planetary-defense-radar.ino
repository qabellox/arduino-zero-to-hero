/*
  ============================================================================
  Arduino Zero to Hero  |  Hackathon 2 — Planetary Defense Radar
  Original sketch : Hackathon-2/Hackathon-2.ino
  Day / module    : Hackathon 2
  Stage           : 06-iot-capstones   |   Difficulty: 5/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : sensor fusion, HC-SR04, Servo sweep, 28BYJ-48 stepper, threshold trigger, modular functions
  Libraries       : Servo (built-in), Stepper (built-in)
  ----------------------------------------------------------------------------
  Combines a sweeping ultrasonic radar with a defensive stepper turret: any object ≤15 cm triggers a 180° stepper sweep forward and back.
  Pin map         : 9: HC-SR04 Trig | 8: HC-SR04 Echo | 10: Radar servo signal | 2: ULN2003 IN1 | 4: ULN2003 IN2 | 3: ULN2003 IN3 | 5: ULN2003 IN4
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
#include <Servo.h>
#include <Stepper.h>

// === Ultrasonic Pins ===
const int trigPin = 9;
const int echoPin = 8;

// === Servo Motor ===
Servo myServo;

// === Stepper Motor ===
const int stepsPerRevolution = 2048;  // for 28BYJ-48 stepper
Stepper defenseStepper(stepsPerRevolution, 2, 4, 3, 5);

// === Variables ===
long duration;
int distance;
int threshold = 15; // cm - activate defense below this distance

// pulseIn() gives up after this long. 25 ms ≈ 4.3 m of round-trip sound, i.e. past
// the HC-SR04's own range, so a missing echo costs 25 ms instead of the 1 s default
// (which used to stall the sweep and the serial stream).
const unsigned long ECHO_TIMEOUT_US = 25000;

// === Distance Function ===
int calculateDistance() {
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);
  duration = pulseIn(echoPin, HIGH, ECHO_TIMEOUT_US);  // bounded wait; 0 = no echo
  distance = duration * 0.034 / 2; // cm
  return distance;
}

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);
  Serial.begin(9600);

  myServo.attach(10);
  defenseStepper.setSpeed(12);  // rpm, adjust for smoother motion

  Serial.println("Planetary Defense Radar Active...");
}

// ---------- loop(): runs forever ----------
void loop() {
  // Sweep radar from left to right
  for (int i = 15; i <= 165; i++) {
    myServo.write(i);
    delay(30);
    distance = calculateDistance();

    Serial.print(i);
    Serial.print(",");
    Serial.print(distance);
    Serial.println(".");

    if (distance <= threshold && distance > 0) {
      activateDefense();
    }
  }

  // Sweep radar from right to left
  for (int i = 165; i >= 15; i--) {
    myServo.write(i);
    delay(30);
    distance = calculateDistance();

    Serial.print(i);
    Serial.print(",");
    Serial.print(distance);
    Serial.println(".");

    if (distance <= threshold && distance > 0) {
      activateDefense();
    }
  }
}

// === Defense Activation ===
void activateDefense() {
  Serial.println("⚠️ Meteor detected! Activating defense system...");
  // Rotate stepper 180° forward and back (1024 steps for 28BYJ-48)
  defenseStepper.step(1024);
  delay(300);
  defenseStepper.step(-1024);
  Serial.println("Defense complete ✅");
}
