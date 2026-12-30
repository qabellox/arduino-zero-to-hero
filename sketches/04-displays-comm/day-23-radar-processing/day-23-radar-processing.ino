/*
  ============================================================================
  Arduino Zero to Hero  |  Sweeping Ultrasonic Radar + Processing Plot
  Original sketch : Day_23_Radar/Day_23_Radar.ino
  Day / module    : Day 23
  Stage           : 04-displays-comm   |   Difficulty: 4/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : HC-SR04 pulseIn, Servo sweep, distance formula, CSV serial protocol, tone() alarm
  Libraries       : Servo (built-in)
  ----------------------------------------------------------------------------
  Sweeps a servo from 15° to 165° while measuring distance with an HC-SR04, triggers an LED/buzzer below 20 cm, and streams `angle,distance.` to the Processing radar visualizers.
  Pin map         : 10: HC-SR04 Trig | 11: HC-SR04 Echo | 12: Servo signal | 7: Passive buzzer (+) | 8: Alarm LED (via 220 Ω)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
#include <Servo.h>

// Ultrasonic Sensor Pins
const int trigPin = 10;
const int echoPin = 11;

// Buzzer & LED Pins
const int buzzerPin = 7;
const int ledPin = 8;

// Distance Threshold (in cm) - Adjust as needed
const int dangerDistance = 20;

// Servo & Sensor Variables
Servo myServo;
long duration;
int distance;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);
  pinMode(buzzerPin, OUTPUT);  // Buzzer as output
  pinMode(ledPin, OUTPUT);     // LED as output
  Serial.begin(9600);
  myServo.attach(12);          // Servo on Pin 12
}

// ---------- loop(): runs forever ----------
void loop() {
  // Sweep from 15° to 165°
  for (int i = 15; i <= 165; i++) {
    myServo.write(i);
    delay(30);
    distance = calculateDistance();

    // If object is too close, activate alarm
    if (distance < dangerDistance) {
      digitalWrite(ledPin, HIGH);  // LED ON
      tone(buzzerPin, 1000);       // Buzzer beeps (1kHz)
    } else {
      digitalWrite(ledPin, LOW);   // LED OFF
      noTone(buzzerPin);           // Buzzer OFF
    }

    Serial.print(i);
    Serial.print(",");
    Serial.print(distance);
    Serial.print(".");
  }

  // Sweep back from 165° to 15°
  for (int i = 165 ; i > 15; i--) {
    myServo.write(i);
    delay(30);
    distance = calculateDistance();

    if (distance < dangerDistance) {
      digitalWrite(ledPin, HIGH);
      tone(buzzerPin, 1000);
    } else {
      digitalWrite(ledPin, LOW);
      noTone(buzzerPin);
    }

    Serial.print(i);
    Serial.print(",");
    Serial.print(distance);
    Serial.print(".");
  }
}

// Calculate distance from ultrasonic sensor
int calculateDistance() {
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);
  duration = pulseIn(echoPin, HIGH);
  distance = duration * 0.034 / 2;
  return distance;
}
