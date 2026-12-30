/*
  ============================================================================
  Arduino Zero to Hero  |  Barometric Altimeter with Exponential Smoothing
  Original sketch : Day_37/Day_37.ino
  Day / module    : Day 37
  Stage           : 04-displays-comm   |   Difficulty: 5/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : barometric formula, reference pressure, exponential moving average, I2C sensor fusion, OLED UI
  Libraries       : Adafruit GFX Library, Adafruit SSD1306, Adafruit BMP085 Library
  ----------------------------------------------------------------------------
  Press a button at your starting point to calibrate base pressure, then computes relative altitude in feet with a 95%/5% smoothing filter.
  Pin map         : A4: OLED SDA (I2C) | A5: OLED SCL (I2C) | A4: BMP085 SDA (shared I2C) | A5: BMP085 SCL (shared I2C) | 3: Set-base button
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
#include <SPI.h>
#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include <Adafruit_BMP085.h>

int screenWidth = 128;
int screenHeight = 64;
int oledReset = -1;
#define SCREEN_ADDRESS 0x3C
Adafruit_SSD1306 oled(screenWidth, screenHeight, &Wire, oledReset);

Adafruit_BMP085 BP;
float haveBase;
float pressure;
float basePressure;
bool measure = false;
float Height = 0;
float HeightNow = 0;

int butPin = 3;
int butVal;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  Serial.begin(9600);
  BP.begin();
  pinMode(butPin, INPUT_PULLUP);
  oled.begin(SSD1306_SWITCHCAPVCC, SCREEN_ADDRESS);
  oled.clearDisplay();
  oled.setTextColor(WHITE);
  oled.setTextSize(1);
}

// ---------- loop(): runs forever ----------
void loop() {
  // Read the button state (0 = pressed, 1 = not pressed due to INPUT_PULLUP)
  butVal = digitalRead(butPin);

  // Read current pressure from BMP085 sensor
  pressure = BP.readPressure();

  // Clear the OLED display to remove previous content
  oled.clearDisplay();

  // Set text cursor to top-left position (0,0)
  oled.setCursor(0, 0);

  // Always display welcome message at the top
  oled.println("Altitude Measurer");
  oled.println("----------------");

  // Check if button is pressed AND we haven't set base pressure yet
  if(butVal == 0 && !haveBase){
    // Button pressed - set base pressure
    basePressure = BP.readPressure();  // Take one pressure reading as reference
    haveBase = true;                   // Mark that base is set
    oled.println("Base set!");         // Display confirmation
    oled.println("Measuring...");      // Show we're now measuring
  }
  // If base is not set and button not pressed (waiting state)
  else if(!haveBase) {
    // Display instructions for user
    oled.println("Place on Base,");
    oled.println("press button");
    oled.println("");                   // Empty line for spacing

    // Show current pressure reading
    oled.print("Curr: ");
    oled.print(pressure);              // Display raw pressure value
    oled.println(" Pa");               // Show units
  }
  // If base pressure has been set (measuring mode)
  else if(haveBase) {
    // Calculate current altitude using base pressure
    HeightNow = findHeight(basePressure);

    // Apply smoothing filter: 95% previous value + 5% new reading
    Height = 0.95 * Height + 0.05 * HeightNow;

    // Display altitude information
    oled.println("Altitude:");

    // Show current (raw) altitude
    oled.print("Now: ");
    oled.print(HeightNow, 1);          // Display with 1 decimal place
    oled.println(" ft");               // Show in feet

    // Show smoothed (averaged) altitude
    oled.print("Avg: ");
    oled.print(Height, 1);             // Display with 1 decimal place
    oled.println(" ft");               // Show in feet

    oled.println("");                  // Empty line for spacing

    // Display the base pressure reference in hPa
    oled.print("Base: ");
    oled.print(basePressure/100.0, 1); // Convert Pa to hPa, show 1 decimal
    oled.println(" hPa");
  }

  // Send all the prepared content to the OLED display
  oled.display();

  // Wait 100ms before next loop iteration
  delay(100);
}

float findHeight(float p0){
  float d;                            // Variable to store final altitude
  float T0 = 288.15;                 // Standard temperature at sea level (15°C in Kelvin)
  float L = 0.0065;                  // Temperature lapse rate (K/m)
  float R = 8.3144598;               // Universal gas constant (J/mol·K)
  float M = 0.0289644;               // Molar mass of Earth's air (kg/mol)
  float g = 9.8;                     // Gravitational acceleration (m/s²)
  float pH;                          // Variable for current pressure

  pH = BP.readPressure();            // Read current pressure from sensor

  // Calculate constant 'c' used in barometric formula
  float c = R * L / (M * g);

  // Barometric formula to calculate altitude in meters:
  // h = (T0 / L) * (1 - (P / P0)^(R*L / (M*g)))
  d = T0 / L * (1 - pow((pH / p0), c));

  d = d * 3.28084; // Convert meters to feet (1 meter = 3.28084 feet)

  return d;         // Return altitude in feet
}
