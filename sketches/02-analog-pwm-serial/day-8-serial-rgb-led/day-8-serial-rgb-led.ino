/*
  ============================================================================
  Arduino Zero to Hero  |  Serial-Controlled RGB LED (12 Colours)
  Original sketch : Day_8_RGB_LED/Day_8_RGB_LED/Day_8_RGB_LED.ino
  Day / module    : Day 8
  Stage           : 02-analog-pwm-serial   |   Difficulty: 2/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : RGB colour mixing, PWM, equalsIgnoreCase, String commands
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Type a colour name (red, green, blue, cyan, yellow, magenta, orange, lime green, gold, silver, brown, white, off) and set a common-cathode RGB LED.
  Pin map         : 11: RGB red anode (via 220 Ω) | 9: RGB green anode (via 220 Ω) | 10: RGB blue anode (via 220 Ω)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
int redPin = 11;  // PWM pin (pin 8 on UNO is NOT PWM)
int greenPin = 9;
int bluePin = 10;
String myColour;
String msg = "What Colour Do You Want?";

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  Serial.begin(9600);
  pinMode(redPin, OUTPUT);
  pinMode(greenPin, OUTPUT);
  pinMode(bluePin, OUTPUT);
}

// ---------- loop(): runs forever ----------
void loop() {
  Serial.println(msg);

  while (Serial.available() == 0) {
    // wait for input
  }

  myColour = Serial.readString();
  myColour.trim(); // remove any whitespace or newline characters

  // Turn all LEDs off first
  digitalWrite(redPin, LOW);
  digitalWrite(greenPin, LOW);
  digitalWrite(bluePin, LOW);

  if (myColour.equalsIgnoreCase("red")) {
    digitalWrite(redPin, HIGH);
  }
  else if (myColour.equalsIgnoreCase("green")) {
    digitalWrite(greenPin, HIGH);
  }
  else if (myColour.equalsIgnoreCase("blue")) {
    digitalWrite(bluePin, HIGH);
  }
  else if (myColour.equalsIgnoreCase("off")) {
    // already turned off above
  }

  else if (myColour =="cyan" || myColour =="Aqua"){
    analogWrite(redPin,0);
    analogWrite(greenPin,255);
    analogWrite(bluePin,255);
  }

   else if (myColour =="yellow" || myColour =="Yellow"){
   analogWrite(redPin,255);
   analogWrite(greenPin,255);
   analogWrite(bluePin,0);
  }

   else if (myColour =="magenta" || myColour =="Magenta"){
   analogWrite(redPin,255);
   analogWrite(greenPin,0);
   analogWrite(bluePin,255);
  }
   else if (myColour =="orange" || myColour =="Orange"){
   analogWrite(redPin,255);
   analogWrite(greenPin,50);
   analogWrite(bluePin,0);
  }

   else if (myColour =="lime green" || myColour =="Lime Green"){
   analogWrite(redPin,50);
   analogWrite(greenPin,255);
   analogWrite(bluePin,0);
  }

   else if (myColour =="gold" || myColour =="Gold"){
   analogWrite(redPin,255);
   analogWrite(greenPin,215);
   analogWrite(bluePin,0);
  }

   else if (myColour =="silver" || myColour =="Silver"){
   analogWrite(redPin,192);
   analogWrite(greenPin,192);
   analogWrite(bluePin,192);
  }

   else if (myColour =="brown" || myColour =="Brown"){
   analogWrite(redPin,165);
   analogWrite(greenPin,42);
   analogWrite(bluePin,42);
  }

   else if (myColour =="white" || myColour =="White"){
   analogWrite(redPin,255);
   analogWrite(greenPin,255);
   analogWrite(bluePin,255);
  }

  else {
    Serial.println("Unknown color. Try 'red', 'green', 'blue','cyan',magenta',yellow,'orange','gold','silver','lime green','brown','white' or 'off'");
}
}
