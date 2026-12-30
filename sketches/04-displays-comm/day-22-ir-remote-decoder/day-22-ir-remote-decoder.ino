/*
  ============================================================================
  Arduino Zero to Hero  |  IR Remote Button Decoder
  Original sketch : Day_22_IR_Sensor/Day_22_IR_Sensor.ino
  Day / module    : Day 22
  Stage           : 04-displays-comm   |   Difficulty: 2/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : IRremote.hpp, NEC command codes, IrReceiver.decode / resume, if / else chain
  Libraries       : IRremote by Armin Joachimsmeyer
  ----------------------------------------------------------------------------
  Decodes NEC remote commands on pin 4 and prints the button name (ONE…NINE, ZERO, OFF, MUTE, VOL±) over Serial.
  Pin map         : 4: IR Receiver OUT
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
#include <IRremote.hpp>

const int IR_PIN = 4;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  Serial.begin(9600);
  IrReceiver.begin(IR_PIN);
  Serial.println("Ready - Press buttons on remote");
}

// ---------- loop(): runs forever ----------
void loop() {
  if (IrReceiver.decode()) {

    //Serial.print("Button code: 0x");
    //Serial.println(IrReceiver.decodedIRData.command, HEX);
    if (IrReceiver.decodedIRData.command == 0xC) {
      Serial.println("ONE");
    }
     else if (IrReceiver.decodedIRData.command == 0x18) {
      Serial.println("TWO");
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
