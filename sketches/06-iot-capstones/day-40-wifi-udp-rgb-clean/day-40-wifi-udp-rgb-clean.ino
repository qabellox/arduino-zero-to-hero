/*
  ============================================================================
  Arduino Zero to Hero  |  WiFi UDP RGB LED — Cleaned-Up Revision
  Original sketch : Day_40_WIFI_RGB_LED_Improved/Day_40_WIFI_RGB_LED_Improved.ino
  Day / module    : Day 40
  Stage           : 06-iot-capstones   |   Difficulty: 4/5
  Target board    : Arduino UNO R4 WiFi
  Concepts        : WiFiS3, WiFiUDP, String parsing, indexOf / substring, input validation
  Libraries       : WiFiS3 (built-in on R4 WiFi)
  ----------------------------------------------------------------------------
  A cleaner `r,g,b` UDP parser on pins 8/9/10 that trims whitespace, validates comma positions, clamps channel values and replies with the applied colour.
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
String response;
// 9, 10 and 11 are the UNO R4 WiFi's officially supported PWM pins (D3, D5, D6,
// D9, D10, D11) — pin 8 has no PWM timer, so the red channel could only blink.
int redPin = 9;
int greenPin = 10;
int bluePin = 11;
int R;
int G;
int B;
int firstComma;
int secondComma;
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
  pinMode(redPin, OUTPUT);
  pinMode(greenPin, OUTPUT);
  pinMode(bluePin,OUTPUT);
  Serial.print("Connecting to ");
  Serial.println(SSID);
  WiFi.begin(SSID, PASS);
  connectWiFi();
  udp.begin(PORT);
  Serial.print("UDP Server started on port ");
  Serial.print(PORT);
  // put your setup code here, to run once:
}

// ---------- loop(): runs forever ----------
void loop() {
  // put your main code here, to run repeatedly:
  if (udp.parsePacket()) {
    dataLen = udp.available();
    Serial.println(dataLen);
    int bytesRead = udp.read(myPacket, min(dataLen, 254));
    if (bytesRead <= 0) {
      // read() returns -1 when the datagram is gone; never index with a negative length.
      Serial.println("UDP: empty packet ignored");
      return;
    }
    myPacket[bytesRead] = 0;   // always NUL-terminate before treating it as a C string
    color = String(myPacket);
    color.trim();
    Serial.println("Received color: " + color);
    firstComma = color.indexOf(',');
    secondComma = color.indexOf(',', firstComma + 1);
    if (firstComma < 0 || secondComma < 0) {
      response = "Invalid format: send R,G,B";
    } else {
      R = constrain(color.substring(0, firstComma).toInt(), 0, 255);
      G = constrain(color.substring(firstComma + 1, secondComma).toInt(), 0, 255);
      B = constrain(color.substring(secondComma + 1).toInt(), 0, 255);
      analogWrite(redPin, R);
      analogWrite(greenPin, G);
      analogWrite(bluePin, B);
      response = "RGB: " + String(R) + "," + String(G) + "," + String(B);
    }
    udp.beginPacket(udp.remoteIP(), udp.remotePort());
    udp.print(response);
    udp.endPacket();
    Serial.println("SENT: " + response);
  }
}
