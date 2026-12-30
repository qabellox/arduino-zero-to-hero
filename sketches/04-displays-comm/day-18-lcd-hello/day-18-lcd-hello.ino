/*
  ============================================================================
  Arduino Zero to Hero  |  First 16×2 LCD Message
  Original sketch : Day_18_LCD_Screen/Day_18_LCD_Screen.ino
  Day / module    : Day 18
  Stage           : 04-displays-comm   |   Difficulty: 2/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : LiquidCrystal, 4-bit parallel LCD, lcd.begin, setCursor / print
  Libraries       : LiquidCrystal (built-in)
  ----------------------------------------------------------------------------
  Initialises a 16×2 character LCD in 4-bit mode and prints 'I Love You' on the top row.
  Pin map         : 7: LCD RS | 8: LCD E | 9: LCD D4 | 10: LCD D5 | 11: LCD D6 | 12: LCD D7
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
#include <LiquidCrystal.h>
int rs = 7;
int en = 8;
int d4 = 9;
int d5 = 10;
int d6 = 11;
int d7 = 12;

LiquidCrystal lcd(rs,en,d4,d5,d6,d7);

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  // put your setup code here, to run once:
lcd.begin(16,2);
}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:
lcd.setCursor(0,0);
lcd.print("I Love You");
}
