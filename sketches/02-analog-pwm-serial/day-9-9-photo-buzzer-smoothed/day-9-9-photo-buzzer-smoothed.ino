/*
  ============================================================================
  Arduino Zero to Hero  |  Light-to-Pitch Theremin (Change Filter)
  Original sketch : Day_9.9_Photo_Buzzer_Deepseek/Day_9.9_Photo_Buzzer_Deepseek.ino
  Day / module    : Day 9.9
  Stage           : 02-analog-pwm-serial   |   Difficulty: 3/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : map(), tone(), delta threshold, noise filtering, state memory
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Maps light level to 100–2000 Hz but only calls `tone()` when the frequency changes by more than 50 Hz, avoiding jitter.
  Pin map         : A0: LDR divider midpoint | 8: Passive buzzer (+)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
const int lightPin = A0;    // Light sensor pin
const int buzzPin = 8;      // Buzzer pin (must be PWM-capable for tone())
int lightVal;               // Raw light reading
int frequency;              // Calculated frequency
int lastFrequency = 0;      // For change detection
const int threshold = 50;   // Minimum frequency change to update tone

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  Serial.begin(9600);
  pinMode(lightPin, INPUT);
  pinMode(buzzPin, OUTPUT);
}

// ---------- loop(): runs forever ----------
void loop() {
  // Read light sensor and map to frequency range (100Hz-2000Hz)
  lightVal = analogRead(lightPin);
  frequency = map(lightVal, 0, 1023, 100, 2000);

  // Only update tone if change is significant
  if (abs(frequency - lastFrequency) > threshold) {
    tone(buzzPin, frequency);  // Continuous tone with new frequency
    lastFrequency = frequency;

    // Print debug info
    Serial.print("Light: ");
    Serial.print(lightVal);
    Serial.print(" | Freq: ");
    Serial.println(frequency);
  }

  delay(50);  // Short delay to stabilize readings
}
