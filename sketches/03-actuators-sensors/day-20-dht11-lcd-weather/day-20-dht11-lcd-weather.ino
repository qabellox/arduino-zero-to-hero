/*
  ============================================================================
  Arduino Zero to Hero  |  DHT11 Temperature & Humidity on 16×2 LCD
  Original sketch : Day_20_DHT_11_Sensor/Day_20_DHT_11_Sensor.ino
  Day / module    : Day 20
  Stage           : 03-actuators-sensors   |   Difficulty: 3/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : DHT11 single-wire sensor, LiquidCrystal 4-bit mode, Celsius/Fahrenheit, sensor warm-up
  Libraries       : DHT sensor library, LiquidCrystal (built-in)
  ----------------------------------------------------------------------------
  Reads DHT11 humidity and temperature every 5 s and prints °C and °F on a 16×2 character LCD.
  Pin map         : 2: DHT11 DATA | 7: LCD RS | 8: LCD E | 9: LCD D4 | 10: LCD D5 | 11: LCD D6 | 12: LCD D7
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
#include <DHT.h>
#include <LiquidCrystal.h>

#define Type DHT11
int sensePin = 2;
DHT HT(sensePin, Type);  // Fixed: comma instead of semicolon
float humidity;
float tempC;
float tempF;
int timeDelay = 5000;    // Fixed variable name (was 'tome')

// LCD connections
int rs = 7;
int en = 8;
int d4 = 9;
int d5 = 10;
int d6 = 11;
int d7 = 12;

LiquidCrystal lcd(rs, en, d4, d5, d6, d7);

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  lcd.begin(16, 2);
  HT.begin();
  delay(timeDelay);  // Allow sensor to stabilize
}

// ---------- loop(): runs forever ----------
void loop() {
  // Corrected function calls (added parentheses):
  humidity = HT.readHumidity();
  tempC = HT.readTemperature();     // Fixed function name (capital T)
  tempF = HT.readTemperature(true); // True for Fahrenheit

  // Display on LCD
  lcd.clear();  // Clear display before new values

  lcd.setCursor(0, 0);
  lcd.print("Humidity: ");
  lcd.print(humidity);
  lcd.print("%");

  lcd.setCursor(0, 1);
  lcd.print("T: ");
  lcd.print(tempC);
  lcd.print("C ");
  lcd.print(tempF);
  lcd.print("F");

  delay(timeDelay);
}
