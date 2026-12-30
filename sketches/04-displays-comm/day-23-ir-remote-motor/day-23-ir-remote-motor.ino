/*
  ============================================================================
  Arduino Zero to Hero  |  IR Remote Motor Controller
  Original sketch : Day_23_IR_Sensor_With_Motor/Day_23_IR_Sensor_With_Motor.ino
  Day / module    : Day 23
  Stage           : 04-displays-comm   |   Difficulty: 3/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : IRremote.hpp, H-bridge motor control, pin conflict avoidance, remote command mapping
  Libraries       : IRremote by Armin Joachimsmeyer
  ----------------------------------------------------------------------------
  Extends the IR decoder with a motor driver: remote ONE drives forward, TWO reverses, OFF stops; other keys print their names.
  Pin map         : 6: IR Receiver OUT | 5: Driver EN / PWM | 4: Driver IN1 (dir1) | 3: Driver IN2 (dir2)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
#include <IRremote.hpp>

const int IR_PIN = 6;  // pin 4 is used by dir1 — the original pin assignment conflicted
void driveMotor(int in1, int in2, int pwm);  // forward declaration

int speedPin = 5;
int dir1 = 4;
int dir2 = 3;
int Speed = 255;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
Serial.begin(115200);
IrReceiver.begin(IR_PIN);
Serial.println("Ready - Press buttons on remote");
pinMode (speedPin,OUTPUT);
pinMode (dir1,OUTPUT);
pinMode (dir2,OUTPUT);
}

// ---------- loop(): runs forever ----------
void loop() {
  if (IrReceiver.decode()) {

    //Serial.print("Button code: 0x");
    //Serial.println(IrReceiver.decodedIRData.command, HEX);
    if (IrReceiver.decodedIRData.command == 0xC) {
      Serial.println("ONE");
      driveMotor(HIGH, LOW, Speed);  // forward
    }
     else if (IrReceiver.decodedIRData.command == 0x18) {
      Serial.println("TWO");
      driveMotor(LOW, HIGH, Speed);  // reverse
   }
    else if (IrReceiver.decodedIRData.command == 0x5E) {
      Serial.println("THREE");
    }
    else if (IrReceiver.decodedIRData.command == 0x8) {
      Serial.println("FOUR");
    }
    else if (IrReceiver.decodedIRData.command == 0x1C) {
      Serial.println("FIVE");
   }
   else if (IrReceiver.decodedIRData.command == 0x5A) {
      Serial.println("SIX");
  }
  else if (IrReceiver.decodedIRData.command == 0x42) {
      Serial.println("SEVEN");
  }
  else if (IrReceiver.decodedIRData.command == 0x52) {
      Serial.println("EIGHT");
  }
  else if (IrReceiver.decodedIRData.command == 0x4A) {
      Serial.println("NINE");
  }
  else if (IrReceiver.decodedIRData.command == 0x16) {
      Serial.println("ZERO");
  }
  else if (IrReceiver.decodedIRData.command == 0x45) {
      Serial.println("OFF");
      driveMotor(LOW, LOW, 0);  // stop
  }
  else if (IrReceiver.decodedIRData.command == 0x47) {
      Serial.println("MUTE");
  }
  else if (IrReceiver.decodedIRData.command == 0x15) {
      Serial.println("VOL-");
  }
  else if (IrReceiver.decodedIRData.command == 0x9) {
      Serial.println("VOL+");
  }

    IrReceiver.resume();
    delay(100);
  }
}

void driveMotor(int in1, int in2, int pwm) {
  digitalWrite(dir1, in1);
  digitalWrite(dir2, in2);
  analogWrite(speedPin, pwm);
}
