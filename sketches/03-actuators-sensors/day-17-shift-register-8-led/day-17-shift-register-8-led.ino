/*
  ============================================================================
  Arduino Zero to Hero  |  74HC595 Shift Register 8-LED Chaser
  Original sketch : Day_17_Shift_Register/Day_17_Shift_Register.ino
  Day / module    : Day 17
  Stage           : 03-actuators-sensors   |   Difficulty: 3/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : serial-in parallel-out, shiftOut(), bit masks, latch/clock/data, pins expansion
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Shifts 8 single-bit patterns through a 74HC595 using only 3 Arduino pins to run an 8-LED chaser.
  Pin map         : 11: 74HC595 RCLK (latch) | 9: 74HC595 SRCLK (clock) | 12: 74HC595 SER (data) | 74HC595 Q0–Q7: 8 LEDs via 220 Ω | 74HC595 VCC/GND: 5 V / GND
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int latchPin =11;
int clockPin = 9;
int dataPin = 12;
int wait = 750;

byte LED1 = 0b10000000;
byte LED2 = 0b00000001;
byte LED3 = 0b01000000;
byte LED4 = 0b00000010;

byte LED5 = 0b00100000;
byte LED6 = 0b00000100;
byte LED7 = 0b00010000;
byte LED8 = 0b00001000;  // 8-bit mask (the original literal had 9 bits and collided with LED7)

 void setup() {
  // put your setup code here, to run once:

Serial.begin(9600);  // begin(), not print()
pinMode(latchPin,OUTPUT);
pinMode(clockPin,OUTPUT);
pinMode(dataPin,OUTPUT);
}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:
digitalWrite(latchPin,LOW);
shiftOut(dataPin,clockPin,LSBFIRST,LED1);
digitalWrite(latchPin,HIGH);

delay(wait);

digitalWrite(latchPin,LOW);
shiftOut(dataPin,clockPin,LSBFIRST,LED2);
digitalWrite(latchPin,HIGH);

delay(wait);

digitalWrite(latchPin,LOW);
shiftOut(dataPin,clockPin,LSBFIRST,LED3);
digitalWrite(latchPin,HIGH);

delay(wait);

digitalWrite(latchPin,LOW);
shiftOut(dataPin,clockPin,LSBFIRST,LED4);
digitalWrite(latchPin,HIGH);

delay(wait);

digitalWrite(latchPin,LOW);
shiftOut(dataPin,clockPin,LSBFIRST,LED5);
digitalWrite(latchPin,HIGH);

delay(wait);

digitalWrite(latchPin,LOW);
shiftOut(dataPin,clockPin,LSBFIRST,LED6);
digitalWrite(latchPin,HIGH);

delay(wait);

digitalWrite(latchPin,LOW);
shiftOut(dataPin,clockPin,LSBFIRST,LED7);
digitalWrite(latchPin,HIGH);

delay(wait);

digitalWrite(latchPin,LOW);
shiftOut(dataPin,clockPin,LSBFIRST,LED8);
digitalWrite(latchPin,HIGH);

delay(wait);

}
