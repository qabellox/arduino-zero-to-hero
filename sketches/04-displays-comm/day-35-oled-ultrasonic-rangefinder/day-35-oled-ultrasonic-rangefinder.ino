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

void signalFault();

int butPin = 12;
int butVal = 1;
int oldVal = 1;
bool measuring = false;  // Flag to track if we're measuring

int echoPin = 4;
int trigPin = 3;
long pingTime;
float targDist;
float in;

// pulseIn() gives up after this long. 30 ms ≈ 5 m of round-trip sound — beyond the
// HC-SR04's range — so a missing echo costs 30 ms instead of the 1 s default,
// which used to freeze the button and the display for a full second.
const unsigned long ECHO_TIMEOUT_US = 30000;
const float NO_ECHO = -1.0;   // sentinel: nothing within range

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  Serial.begin(9600);
  pinMode(trigPin, OUTPUT);
  pinMode(butPin, INPUT_PULLUP);
  pinMode(echoPin, INPUT);

  // Initialize display. begin() allocates the 1 KB frame buffer and talks I2C:
  // if it returns false the panel is not answering (wrong address, SDA/SCL swapped),
  // and every later call would silently draw into a buffer nobody displays.
  if (!oled.begin(SSD1306_SWITCHCAPVCC, SCREEN_ADDRESS)) {
    Serial.println(F("SSD1306 init failed - check SDA/SCL wiring, or try address 0x3D"));
    signalFault();          // flash the on-board LED: this failure is visible without Serial
  }

  oled.clearDisplay();
  oled.display();
}

// Blink the built-in LED forever so a display failure is obvious even with no
// Serial Monitor attached. 5 Hz, no display calls: nothing here can hang.
void signalFault() {
  pinMode(LED_BUILTIN, OUTPUT);
  while (true) {
    digitalWrite(LED_BUILTIN, HIGH);
    delay(100);
    digitalWrite(LED_BUILTIN, LOW);
    delay(100);
  }
}

// ---------- loop(): runs forever ----------
// Everything the screen shows is summarised in one small struct. The OLED is only
// cleared and redrawn when that summary changes, which removes the flicker and the
// 100 % I2C duty cycle of repainting an identical frame twenty times a second.
struct ScreenState {
  bool measuring;
  bool pressed;
  long distanceMm;        // -1 when there is no echo
};

ScreenState shown = {false, false, -2};   // -2 forces the first paint

void loop() {
  butVal = digitalRead(butPin);

  // Falling edge = a new press
  if (butVal == LOW && oldVal == HIGH) {
    measuring = !measuring;
    Serial.println(measuring ? F("Measuring STARTED") : F("Measuring STOPPED"));
    delay(50);                            // debounce
  }

  ScreenState next;
  next.measuring = measuring;
  next.pressed = (butVal == LOW);
  if (measuring) {
    measureDistance();
    next.distanceMm = (targDist == NO_ECHO) ? -1 : (long)(targDist * 10.0);
  } else {
    next.distanceMm = -2;                 // standby screen: no distance shown
  }

  if (next.measuring != shown.measuring || next.pressed != shown.pressed ||
      next.distanceMm != shown.distanceMm) {
    renderScreen(next);
    shown = next;
  }

  oldVal = butVal;
  delay(50);                              // 20 Hz polling: responsive, still debounced
}

void renderScreen(const ScreenState &s) {
  oled.clearDisplay();
  oled.setTextColor(WHITE);
  oled.setTextSize(1);
  oled.setCursor(0, 0);

  if (s.measuring) {
    oled.println(F("MEASURING MODE"));
    oled.println(F("-------------"));
    if (s.distanceMm < 0) {
      oled.println(F("Out of range"));
      oled.println(F("(no echo)"));
      oled.println(F(""));
    } else {
      oled.print(F("Distance: "));
      oled.print(s.distanceMm / 10.0, 1);
      oled.println(F(" cm"));

      oled.print(F("Distance: "));
      oled.print(s.distanceMm / 254.0, 1);
      oled.println(F(" in"));
    }
    oled.println(F(""));
    oled.println(F("Press button to stop"));
  } else {
    oled.println(F("READY TO MEASURE"));
    oled.println(F("-------------"));
    oled.println(F("Press button to"));
    oled.println(F("start measuring"));
    oled.println(F(""));
    oled.println(F("Target: Ready"));
  }

  oled.setCursor(0, 55);
  oled.print(F("Button: "));
  oled.println(s.pressed ? F("PRESSED") : F("READY"));

  oled.display();
}

void measureDistance() {
  // The HC-SR04 needs a clean 10 us trigger pulse
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);

  pingTime = pulseIn(echoPin, HIGH, ECHO_TIMEOUT_US);   // bounded wait (30 ms, ~5 m)
  if (pingTime == 0) {
    targDist = NO_ECHO;   // nothing came back within range
    in = NO_ECHO;
    return;
  }
  targDist = (pingTime * 0.0343) / 2;   // speed of sound 343 m/s, round trip
  in = targDist / 2.54;
}
