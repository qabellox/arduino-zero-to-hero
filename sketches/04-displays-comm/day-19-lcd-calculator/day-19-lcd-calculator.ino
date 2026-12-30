/*
  ============================================================================
  Arduino Zero to Hero  |  Serial Calculator with LCD Output
  Original sketch : Day_19_LCD_Calculator/Day_19_LCD_Calculator.ino
  Day / module    : Day 19
  Stage           : 04-displays-comm   |   Difficulty: 3/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : Serial.parseFloat, String operator, if / else if, divide-by-zero guard, lcd.clear
  Libraries       : LiquidCrystal (built-in)
  ----------------------------------------------------------------------------
  Prompts over Serial for two numbers and an operator (+, −, *, /), then shows the result or an error on a 16×2 LCD.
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

float firstNum;
float secondNum;
float answer;
String op;
LiquidCrystal lcd(rs,en,d4,d5,d6,d7);

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  // put your setup code here, to run once:
  lcd.begin(16,2);
  Serial.begin(9600);
}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:
  lcd.clear();
  lcd.setCursor(0,0);
  lcd.print("Input first Num");
  while (Serial.available() == 0) {
    // wait for input
  }
  firstNum = Serial.parseFloat();
  Serial.read(); // Clear the buffer

  lcd.clear();
  lcd.setCursor(0,0);
  lcd.print("Input second Num");
  while (Serial.available() == 0) {
    // wait for input
  }
  secondNum = Serial.parseFloat();
  Serial.read(); // Clear the buffer

  lcd.clear();
  lcd.setCursor(0,0);
  lcd.print("Input Operator");
  lcd.setCursor(0,1);
  lcd.print("+,-,*,/");
  while (Serial.available() == 0) {
    // wait for input
  }
  op = Serial.readString(); // Read the operator as a string
  Serial.read(); // Clear the buffer

  lcd.clear();
  lcd.setCursor(0,0);

  if (op == "+") {
    answer = firstNum + secondNum;
    lcd.print("Answer is ");
    lcd.print(answer);
  }
  else if (op == "-") {
    answer = firstNum - secondNum;
    lcd.print("Answer is ");
    lcd.print(answer);
  }
  else if (op == "*") {
    answer = firstNum * secondNum;
    lcd.print("Answer is ");
    lcd.print(answer);
  }
  else if (op == "/") {
    if (secondNum != 0) {
      answer = firstNum / secondNum;
      lcd.print("Answer is ");
      lcd.print(answer);
    } else {
      lcd.print("Error: Div by 0");
    }
  }
  else {
    lcd.print("Invalid operator");
  }

  delay(5000); // Give time to read the result
}
