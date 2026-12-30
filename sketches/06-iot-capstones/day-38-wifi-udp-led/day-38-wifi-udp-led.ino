/*
  ============================================================================
  Arduino Zero to Hero  |  WiFi UDP Single-Intensity RGB LED
  Original sketch : Day_38_WiFi_LED/Day_38_WiFi_LED.ino
  Day / module    : Day 38
  Stage           : 06-iot-capstones   |   Difficulty: 4/5
  Target board    : Arduino UNO R4 WiFi
  Concepts        : WiFiS3, WiFiUDP, UDP server, packet parsing, secrets.h hygiene
  Libraries       : WiFiS3 (built-in on R4 WiFi)
  ----------------------------------------------------------------------------
  Joins WiFi, opens a UDP server on port 12345 and sets all three RGB channels to a brightness received as a text number (0–255).
  Pin map         : 9: RGB red anode (via 220 Ω) | 10: RGB green anode (via 220 Ω) | 11: RGB blue anode (via 220 Ω)
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
#include <WiFiS3.h>
#include "secrets.h"

WiFiUDP udp;
int PORT = 12345;
char myPacket[255] = {0};
int dataLen;
int colorIntensity;
String response;

int redPin = 9;
int greenPin = 10;
int bluePin = 11;
// Wait for the network, but never forever: a typo in secrets.h must not hang the board.
bool connectWiFi(unsigned long timeoutMs = 20000) {
  unsigned long start = millis();
  while (WiFi.status() != WL_CONNECTED && millis() - start < timeoutMs) {
    delay(250);
    Serial.print(".");
  }
  if (WiFi.status() != WL_CONNECTED) {
    Serial.println();
    Serial.println("WiFi connect TIMEOUT - check SSID/PASS in secrets.h and use a 2.4 GHz network.");
    return false;
  }
  Serial.println();
  Serial.println("Connected to WiFi");
  Serial.println(WiFi.localIP());
  return true;
}

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  Serial.begin(9600);
  pinMode(9, OUTPUT);
  pinMode(10, OUTPUT);
  pinMode(11, OUTPUT);

  Serial.print("Connecting to ");
  Serial.println(SSID);
  WiFi.begin(SSID, PASS);

  connectWiFi();
  udp.begin(PORT);
  Serial.print("UDP Server started on port ");
  Serial.println(PORT);
  digitalWrite(9, LOW);
  digitalWrite(10, LOW);
  digitalWrite(11, LOW);
}

// ---------- loop(): runs forever ----------
void loop() {
  if (udp.parsePacket()) {
    dataLen = udp.available();
    int bytesRead = udp.read(myPacket, min(dataLen, 254));
    if (bytesRead <= 0) {
      // read() returns -1 when the datagram is gone; never index with a negative length.
      Serial.println("UDP: empty packet ignored");
      return;
    }
    myPacket[bytesRead] = 0;   // always NUL-terminate before treating it as a C string
    colorIntensity = constrain(atoi(myPacket), 0, 255);
    response = "Intensity: " + String(colorIntensity);

    analogWrite(redPin, colorIntensity);
    analogWrite(greenPin, colorIntensity);
    analogWrite(bluePin, colorIntensity);

    udp.beginPacket(udp.remoteIP(), udp.remotePort());
    udp.print(response);
    udp.endPacket();
    Serial.println("SENT: " + response);
  }
}
