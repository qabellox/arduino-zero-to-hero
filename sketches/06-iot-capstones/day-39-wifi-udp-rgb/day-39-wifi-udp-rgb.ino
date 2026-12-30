/*
  ============================================================================
  Arduino Zero to Hero  |  WiFi UDP Full RGB LED (r,g,b)
  Original sketch : Day_39_WIFI_RGB_LED/Day_39_WIFI_RGB_LED.ino
  Day / module    : Day 39
  Stage           : 06-iot-capstones   |   Difficulty: 4/5
  Target board    : Arduino UNO R4 WiFi
  Concepts        : WiFiS3, WiFiUDP, CSV packet parsing, constrain(), dual-mode fallback
  Libraries       : WiFiS3 (built-in on R4 WiFi)
  ----------------------------------------------------------------------------
  Receives UDP packets in either `r,g,b` format (e.g. `255,80,0`) or a single intensity value, and drives the RGB LED accordingly.
  Pin map         : 9: RGB red anode (via 220 Ω) | 10: RGB green anode (via 220 Ω) | 11: RGB blue anode (via 220 Ω)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
#include <WiFiS3.h>
#include "secrets.h"

WiFiUDP udp;
int PORT = 12345;
char myPacket[255];
int dataLen;
String color;
int colorIntensity;
String response;

int redPin = 9;
int greenPin = 10;
int bluePin = 11;

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  Serial.begin(9600);
  pinMode(9, OUTPUT);
  pinMode(10, OUTPUT);
  pinMode(11, OUTPUT);

  Serial.print("Connecting to ");
  Serial.println(SSID);
  WiFi.begin(SSID, PASS);

  while (WiFi.status() != WL_CONNECTED) {
    delay(100);
    Serial.print(".");
  }

  Serial.println("\nConnected to WiFi");
  Serial.println(WiFi.localIP());
  udp.begin(PORT);
  Serial.print("UDP Server started on port ");
  Serial.println(PORT);
}

// ---------- loop(): runs forever ----------
void loop() {

  if (udp.parsePacket()) {
    dataLen = udp.available();
    if (dataLen > 0) {
      memset(myPacket, 0, sizeof(myPacket));
      int bytesRead = udp.read(myPacket, min(dataLen, 254));
      myPacket[bytesRead] = 0;

      Serial.print("Received: ");
      Serial.println(myPacket);

      String data = String(myPacket);

      // Parse comma-separated RGB values
      int firstComma = data.indexOf(',');
      int secondComma = data.indexOf(',', firstComma + 1);

      if (firstComma > 0 && secondComma > firstComma) {
        int red = data.substring(0, firstComma).toInt();
        int green = data.substring(firstComma + 1, secondComma).toInt();
        int blue = data.substring(secondComma + 1).toInt();

        // Constrain to 0-255
        red = constrain(red, 0, 255);
        green = constrain(green, 0, 255);
        blue = constrain(blue, 0, 255);

        analogWrite(9, red);
        analogWrite(10, green);
        analogWrite(11, blue);

        response = "RGB: " + String(red) + "," + String(green) + "," + String(blue);
      } else {
        // Single intensity mode (original)
        colorIntensity = constrain(atoi(myPacket), 0, 255);
        analogWrite(redPin, colorIntensity);
        analogWrite(greenPin, colorIntensity);
        analogWrite(bluePin, colorIntensity);
        response = "Intensity: " + String(colorIntensity);
      }

      udp.beginPacket(udp.remoteIP(), udp.remotePort());
      udp.print(response);
      udp.endPacket();
      Serial.println("SENT: " + response);
    }
   }
  }
