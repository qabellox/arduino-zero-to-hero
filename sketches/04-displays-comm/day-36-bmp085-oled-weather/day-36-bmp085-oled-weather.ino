/*
  ============================================================================
  Arduino Zero to Hero  |  BMP085 Pressure & Temperature on OLED
  Original sketch : Day_36_Air_Pressure_Sensor/Day_36_Air_Pressure_Sensor.ino
  Day / module    : Day 36
  Stage           : 04-displays-comm   |   Difficulty: 3/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : BMP085 I2C sensor, Adafruit_BMP085, Pascals, OLED readout
  Libraries       : Adafruit GFX Library, Adafruit SSD1306, Adafruit BMP085 Library
  ----------------------------------------------------------------------------
  Reads barometric pressure in Pascals and temperature in °C from a BMP085 and displays both on an OLED every second.
  Pin map         : A4: OLED SDA (I2C) | A5: OLED SCL (I2C) | A4: BMP085 SDA (shared I2C bus) | A5: BMP085 SCL (shared I2C bus)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
#include <SPI.h>
#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

int screenWidth = 128;
int screenHeight = 64;
int oledReset = -1;
#define SCREEN_ADDRESS 0x3C
Adafruit_SSD1306 oled(screenWidth, screenHeight, &Wire, oledReset);

#include <Adafruit_BMP085.h>
Adafruit_BMP085 BP;
float pressure;
float tempC;
bool BMPConnected;
// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  // put your setup code here, to run once:
  Serial.begin(9600);
  BMPConnected = BP.begin();
  oled.begin(SSD1306_SWITCHCAPVCC, SCREEN_ADDRESS);
  oled.clearDisplay();
  oled.display();

  oled.println("Reading Temperature and Pressure........");
}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:

  pressure = BP.readPressure();
  tempC = BP.readTemperature();

  oled.clearDisplay();
  oled.setCursor(0, 0);
  oled.setTextColor(WHITE);
  oled.setTextSize(1);

  oled.println("Pressure: ");
  oled.print(pressure);
  oled.println(" Pascals");
  oled.println("Temperature: ");
  oled.print(tempC);
  oled.println(" C");

  oled.display();
  delay(1000);
}
