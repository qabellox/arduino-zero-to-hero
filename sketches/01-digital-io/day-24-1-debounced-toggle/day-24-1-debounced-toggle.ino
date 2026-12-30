/*
  ============================================================================
  Arduino Zero to Hero  |  Clean Debounced Toggle Switch
  Original sketch : Day_24.1_Toggle_Switch/Day_24.1_Toggle_Switch.ino
  Day / module    : Day 24.1
  Stage           : 01-digital-io   |   Difficulty: 2/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : mechanical bounce, debounce, falling edge, state machine, boolean toggle
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  A refined toggle: waits 50 ms after the first press edge and re-reads the pin before flipping the LED state, rejecting switch bounce.
  Pin map         : 7: Push button | 2: Red LED (anode via 220 Ω)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int redPin = 2;
int butPin = 7;
int butVal;
int oldVal = 1;  // Start with button not pressed (pull-up)
int LEDState = 0;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  pinMode(redPin, OUTPUT);
  pinMode(butPin, INPUT_PULLUP);
}

// ---------- loop(): runs forever ----------
void loop() {
  butVal = digitalRead(butPin);

  // Detect button press (transition from not pressed to pressed)
  if (butVal == 0 && oldVal == 1) {
    delay(50);  // Debounce delay
    butVal = digitalRead(butPin);  // re-read after the bounce window
    // Only toggle if button is still pressed after debounce
    if (butVal == 0) {
      LEDState = !LEDState;
      digitalWrite(redPin, LEDState);
    }
  }

  oldVal = butVal;  // Remember current state for next loop
}

//My Own Version:
// int redPin = 7;
// int butPin = 2;
// int butVal;
// int LEDState = 0;
// int oldVal = 1;
// void setup() {
//   // put your setup code here, to run once:
//   pinMode(redPin, OUTPUT);
//   pinMode(butPin, INPUT_PULLUP);
//   digitalWrite(redPin, LEDState);
// }

// void loop() {
//   // put your main code here, to run repeatedly:
//   butVal = digitalRead(butPin);
//   if (butVal == 0) {
//     delay(20);
//     if (butVal == 0 && oldVal == 1)
//       digitalWrite(redPin, !LEDState);
//     LEDState = !LEDState;
//     oldVal = !oldVal;
//   }
//   if (butVal == 0) {
//     delay(50);
//     if (butVal == 0 && oldVal == 0) {
//       digitalWrite(redPin, LEDState);
//       delay(50);
//       LEDState = !LEDState;
//     }
//   }
// }
