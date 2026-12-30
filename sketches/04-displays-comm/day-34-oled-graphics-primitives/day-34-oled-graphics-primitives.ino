/*
  ============================================================================
  Arduino Zero to Hero  |  SSD1306 OLED Graphics Toolkit
  Original sketch : Day_34_OLED_Display/Day_34_OLED_Display.ino
  Day / module    : Day 34
  Stage           : 04-displays-comm   |   Difficulty: 3/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : I2C / Wire, Adafruit_SSD1306, frame buffer, invertDisplay, drawing primitives
  Libraries       : Adafruit GFX Library, Adafruit SSD1306
  ----------------------------------------------------------------------------
  A guided tour of the SSD1306 128×64 OLED: text, inversion, pixels, lines, rectangles, circles and rings.
  Pin map         : A4: OLED SDA (I2C) | A5: OLED SCL (I2C)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
#include <SPI.h>                    // Include SPI library for serial communication (not always needed for I2C)
#include <Wire.h>                   // Include I2C communication library
#include <Adafruit_GFX.h>           // Include graphics library for display functions
#include <Adafruit_SSD1306.h>       // Include SSD1306 OLED display driver library

int screenWidth = 128;              // Define display width in pixels
int screenHeight = 64;              // Define display height in pixels
int oledReset = -1;                 // Set reset pin to -1 (not used)
#define SCREEN_ADDRESS 0x3C         // Define I2C address of the OLED display
Adafruit_SSD1306 oled(screenWidth,screenHeight,&Wire,oledReset);  // Create display object

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  // put your setup code here, to run once:
  Serial.begin(9600);               // Initialize serial communication at 9600 baud rate
  oled.begin(SSD1306_SWITCHCAPVCC, SCREEN_ADDRESS);  // Initialize OLED display with voltage and address
}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:
  oled.clearDisplay();              // Clear the display buffer
  oled.display();                   // Update the physical display (shows blank screen)
  oled.setCursor(0,12);             // Set text cursor position (x=0, y=12 pixels)
  oled.setTextColor(WHITE);         // Set text color to white
  oled.setTextSize(3);              // Set text size (3x default size)
  oled.println(" Hello");           // Print "Hello" and move to next line
  oled.println(" World!");          // Print "World!" and move to next line
  oled.display();                   // Update display to show the text
  delay(1000);                      // Wait for 1 second
  oled.invertDisplay(1);            // Invert display colors (white becomes black, black becomes white)
  delay(1000);                      // Wait for 1 second
  oled.invertDisplay(0);            // Restore normal display colors
  delay(1000);                      // Wait for 1 second

  oled.clearDisplay();              // Clear the display buffer
  oled.drawPixel(64,32,WHITE);      // Draw a single white pixel at center (x=64, y=32)
  oled.display();                   // Update display to show the pixel
  delay(1000);                      // Wait for 1 second

  oled.clearDisplay();              // Clear the display buffer
  oled.drawLine(0,0,127,63,WHITE);  // Draw diagonal line from top-left to bottom-right
  oled.display();                   // Update display to show the line
  delay(1000);                      // Wait for 1 second

  oled.clearDisplay();              // Clear the display buffer
  oled.drawLine(0,32,127,32,WHITE); // Draw horizontal center line
  oled.drawLine(64,0,64,63,WHITE);  // Draw vertical center line (creates crosshair)
  oled.display();                   // Update display to show the lines
  delay(1000);                      // Wait for 1 second

  oled.clearDisplay();              // Clear the display buffer
  oled.drawRect(0,0,128,64,WHITE);  // Draw white rectangle outline around entire display
  oled.display();                   // Update display to show the rectangle
  delay(1000);                      // Wait for 1 second

  oled.clearDisplay();              // Clear the display buffer
  oled.fillRect(0,0,128,64,WHITE);  // Draw filled white rectangle (fills entire display)
  oled.display();                   // Update display to show filled rectangle
  delay(1000);                      // Wait for 1 second

  oled.clearDisplay();              // Clear the display buffer
  oled.fillRect(0,0,128,64,WHITE);  // Fill entire display with white
  oled.fillRect(5,5,118,54,BLACK);  // Draw black rectangle inside to create white border
  oled.display();                   // Update display to show the frame
  delay(1000);                      // Wait for 1 second

  oled.clearDisplay();              // Clear the display buffer
  oled.drawCircle(64,32,31,WHITE);  // Draw white circle outline at center with radius 31
  oled.display();                   // Update display to show the circle
  delay(1000);                      // Wait for 1 second

  oled.clearDisplay();              // Clear the display buffer
  oled.fillCircle(64,32,31,WHITE);  // Draw filled white circle
  oled.fillCircle(64,32,24,BLACK);  // Draw smaller black circle inside to create ring/donut
  oled.display();                   // Update display to show the ring
  delay(1000);                      // Wait for 1 second
}
