/*
  ============================================================================
  Arduino Zero to Hero  |  Touch-Activated RGB Hue Cycle (No Library)
  Original sketch : Day_43_RGB_Hue/Day_43_RGB_Hue.ino
  Day / module    : Day 43
  Stage           : 06-iot-capstones   |   Difficulty: 3/5
  Target board    : Arduino UNO R4 WiFi
  Concepts        : manual RGB colour wheel, PWM, touchRead, modulo counter
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Generates a 768-step red→green→blue→red colour wheel on the hardware-PWM pins 9/10/11 while T2 is touched; no NeoPixel library needed.
  Pin map         : 9: RGB red anode (via 220 Ω) | 10: RGB green anode (via 220 Ω) | 11: RGB blue anode (via 220 Ω) | T2: Capacitive touch pad
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
// Define pins. 9, 10 and 11 are the only officially supported PWM pins on the
// UNO R4 WiFi (D3, D5, D6, D9, D10, D11). Pins 15/16/17 are A1/A2/A3, which have
// no Arduino-supported PWM timer, so dimming there silently degrades to on/off.
#define RED_PIN 9
#define GREEN_PIN 10
#define BLUE_PIN 11
static int step = 0;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  pinMode(RED_PIN, OUTPUT);
  pinMode(GREEN_PIN, OUTPUT);
  pinMode(BLUE_PIN, OUTPUT);
  Serial.begin(115200);
}

// ---------- loop(): runs forever ----------
void loop() {

  if (touchRead(T2) > 20000){// Simple rainbow pattern without HSV
    if (step < 256) {
      // Red to Green transition
      analogWrite(RED_PIN, 255 - step);
      analogWrite(GREEN_PIN, step);
      analogWrite(BLUE_PIN, 0);
    } else if (step < 512) {
      // Green to Blue transition
      analogWrite(RED_PIN, 0);
      analogWrite(GREEN_PIN, 511 - step);
      analogWrite(BLUE_PIN, step - 256);
    } else if (step < 768) {
      // Blue to Red transition
      analogWrite(RED_PIN, step - 512);
      analogWrite(GREEN_PIN, 0);
      analogWrite(BLUE_PIN, 767 - step);
    }
} else{
  analogWrite(RED_PIN, 0);
  analogWrite(GREEN_PIN, 0);
  analogWrite(BLUE_PIN, 0);
}
step = (step + 1) % 768;  // Cycle through steps
delay(10);
}
