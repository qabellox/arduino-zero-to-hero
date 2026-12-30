/*
  ============================================================================
  Arduino Zero to Hero  |  Potentiometer Voltage Readout & Threshold Alarm
  Original sketch : Day_4_Potentiometer,if statemant.ino/Day_4_Potentiometer.ino/Day_4_Potentiometer.ino.ino
  Day / module    : Day 4
  Stage           : 02-analog-pwm-serial   |   Difficulty: 1/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : analogRead, ADC 0–1023 → 0–5 V, if / else, Serial.print
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Converts the potentiometer's 10-bit ADC reading into voltage (0–5 V); above 4 V it sounds the buzzer and blinks a red LED.
  Pin map         : A0: 10 kΩ potentiometer wiper | 9: Red LED (anode via 220 Ω) | 8: Active buzzer (+)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
 const int Vpin = A0;
 int readVal;
 float V2;
 int wait=750;
 int wait2=250;
 int redPin=9;
 const int buzzerPin = 8;
// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  // put your setup code here, to run once:
Serial.begin(9600);
pinMode(Vpin, INPUT);
pinMode(redPin,OUTPUT);
pinMode(buzzerPin, OUTPUT);

}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:
 readVal=analogRead(Vpin);
 V2=(5./1023.)*readVal;
 Serial.print("The potentiometer voltage is ");
 Serial.println (V2);
 if (V2>4.) {
    digitalWrite(buzzerPin, HIGH);
    delay(500);
    digitalWrite(redPin,HIGH);
    delay(wait2);
    digitalWrite(redPin,LOW);
    delay(wait2);
    digitalWrite(redPin,HIGH);
 }
 if (V2<4.) { digitalWrite(redPin,LOW);
             digitalWrite(buzzerPin, LOW);
             delay(500);
             }

 delay(wait);

}
