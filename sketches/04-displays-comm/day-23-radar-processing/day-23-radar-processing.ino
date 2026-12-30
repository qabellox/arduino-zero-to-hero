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

// pulseIn() gives up after this long. 25 ms is ~4.3 m of round-trip sound, i.e.
// further than the HC-SR04 can hear, so a missing echo costs 25 ms instead of
// the 1 s default — which used to stall the sweep and the serial stream.
const unsigned long ECHO_TIMEOUT_US = 25000;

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
    stepTo(i);
  }

  // Sweep back from 165° to 15°
  for (int i = 165 ; i > 15; i--) {
    stepTo(i);
  }
}

// Point the servo, take one reading, drive the alarm and emit one CSV record.
void stepTo(int angle) {
  myServo.write(angle);
  delay(30);                       // let the servo physically arrive
  distance = calculateDistance();

  // -1 means "no echo": nothing in range, so never sound the alarm for it.
  if (distance >= 0 && distance < dangerDistance) {
    digitalWrite(ledPin, HIGH);    // LED ON
    tone(buzzerPin, 1000);         // Buzzer beeps (1 kHz)
  } else {
    digitalWrite(ledPin, LOW);     // LED OFF
    noTone(buzzerPin);             // Buzzer OFF
  }

  Serial.print(angle);
  Serial.print(",");
  Serial.print(distance);          // -1 = no echo / out of range
  Serial.print(".");
}

// Calculate distance from ultrasonic sensor (cm). Returns -1 when nothing echoes.
int calculateDistance() {
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);
  duration = pulseIn(echoPin, HIGH, ECHO_TIMEOUT_US);  // bounded wait
  if (duration == 0) {                                // timed out: no obstacle echo
    return -1;
  }
  distance = duration * 0.034 / 2;
  return distance;
}
