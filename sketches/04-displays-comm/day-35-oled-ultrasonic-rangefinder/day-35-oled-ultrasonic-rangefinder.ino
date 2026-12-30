/*
  ============================================================================
  Arduino Zero to Hero  |  OLED Ultrasonic Rangefinder (cm & inches)
  Original sketch : Day_35_Ultrasonic_Sensor/Day_35_Ultrasonic_Sensor.ino
  Day / module    : Day 35
  Stage           : 04-displays-comm   |   Difficulty: 3/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : HC-SR04, button edge toggle, state flag, cm ↔ inches, OLED UI
  Libraries       : Adafruit GFX Library, Adafruit SSD1306
  ----------------------------------------------------------------------------
  A button toggles continuous distance measurement; the OLED shows the range in centimetres and inches or a standby screen.
  Pin map         : A4: OLED SDA (I2C) | A5: OLED SCL (I2C) | 3: HC-SR04 Trig | 4: HC-SR04 Echo | 12: Measurement toggle button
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

int butPin = 12;
int butVal = 1;
int oldVal = 1;
bool measuring = false;  // Flag to track if we're measuring

int echoPin = 4;
int trigPin = 3;
long pingTime;
float targDist;
float in;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  Serial.begin(9600);
  pinMode(trigPin, OUTPUT);
  pinMode(butPin, INPUT_PULLUP);
  pinMode(echoPin, INPUT);

  // Initialize display
  oled.begin(SSD1306_SWITCHCAPVCC, SCREEN_ADDRESS);

  oled.clearDisplay();
  oled.display();
}

// ---------- loop(): runs forever ----------
void loop() {
  // Read button state
  butVal = digitalRead(butPin);

  // Check for button press (falling edge)
  if (butVal == LOW && oldVal == HIGH) {
    // Toggle measuring state
    measuring = !measuring;
    Serial.println(measuring ? "Measuring STARTED" : "Measuring STOPPED");
    delay(50); // Debounce delay
  }

  // Update display
  oled.clearDisplay();
  oled.setCursor(0, 0);
  oled.setTextColor(WHITE);
  oled.setTextSize(1);

  if (measuring) {
    // Take measurement and display results
    measureDistance();

    oled.println("MEASURING MODE");
    oled.println("-------------");
    oled.print("Distance: ");
    oled.print(targDist);
    oled.println(" cm");

    oled.print("Distance: ");
    oled.print(in);
    oled.println(" in");

    oled.println("");
    oled.println("Press button to stop");
  } else {
    // Display standby message
    oled.println("READY TO MEASURE");
    oled.println("-------------");
    oled.println("Press button to");
    oled.println("start measuring");
    oled.println("");
    oled.println("Target: Ready");
  }

  // Display button state
  oled.setCursor(0, 55);
  oled.print("Button: ");
  oled.println(butVal == LOW ? "PRESSED" : "READY");

  oled.display();

  oldVal = butVal;
  delay(100); // Short delay to stabilize readings
}

void measureDistance() {
  // Measure distance

  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);

  pingTime = pulseIn(echoPin, HIGH);
  targDist = (pingTime * 0.0343) / 2; // Calculate distance in cm

  // Convert to inches if needed
  in = targDist / 2.54;
}
