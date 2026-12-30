// -------------------- LIBRARIES --------------------
import processing.serial.*;

// -------------------- SERIAL --------------------
Serial myPort;
String data = "";
String angle = "";
String distance = "";
int iAngle = 0;
int iDistance = 0;

// -------------------- SETUP --------------------
void setup() {
  size(1200, 700);
  smooth();

  // ⚠️ Change COM port as needed (check Tools > Serial Port in Arduino IDE)
  myPort = new Serial(this, "COM3", 9600);
  myPort.bufferUntil('.');  // Wait for '.' which ends each packet
}

// -------------------- DRAW LOOP --------------------
void draw() {
  background(0);
  drawRadar();
  drawLine();
  drawObject();
  drawText();
}

// -------------------- SERIAL EVENT --------------------
void serialEvent(Serial myPort) {
  data = myPort.readStringUntil('.'); // read until '.'
  if (data != null) {
    data = trim(data);
    // Expected format: "angle,distance"
    if (data.contains(",")) {
      String[] values = split(data, ',');
      if (values.length == 2) {
        try {
          iAngle = int(values[0]);
          iDistance = int(values[1]);
        } catch (Exception e) {
          println("Parse error: " + data);
        }
      }
    }
  }
}

// -------------------- DRAW RADAR --------------------
void drawRadar() {
  pushMatrix();
  translate(width/2, height - 80);

  stroke(0, 255, 0);
  strokeWeight(2);
  noFill();

  // Concentric arcs
  arc(0, 0, 1000, 1000, PI, TWO_PI);
  arc(0, 0, 750, 750, PI, TWO_PI);
  arc(0, 0, 500, 500, PI, TWO_PI);
  arc(0, 0, 250, 250, PI, TWO_PI);

  // Angle lines every 30°
  for (int a = 0; a <= 180; a += 30) {
    line(0, 0, 500 * cos(radians(a)), -500 * sin(radians(a)));
  }

  popMatrix();
}

// -------------------- DRAW SWEEP LINE --------------------
void drawLine() {
  pushMatrix();
  translate(width/2, height - 80);
  stroke(0, 255, 0);
  strokeWeight(2);
  float x = 500 * cos(radians(iAngle));
  float y = -500 * sin(radians(iAngle));
  line(0, 0, x, y);
  popMatrix();
}

// -------------------- DRAW OBJECT --------------------
void drawObject() {
  if (iDistance > 0 && iDistance < 40) {
    pushMatrix();
    translate(width/2, height - 80);
    stroke(255, 0, 0);
    strokeWeight(8);

    float scaledDist = map(iDistance, 0, 40, 0, 500);
    float x = scaledDist * cos(radians(iAngle));
    float y = -scaledDist * sin(radians(iAngle));
    point(x, y);
    popMatrix();
  }
}

// -------------------- DRAW TEXT --------------------
void drawText() {
  fill(0);
  rect(0, height - 70, width, 70);

  fill(0, 255, 0);
  textSize(22);
  textAlign(LEFT);

  text("Angle: " + iAngle + "°", 50, height - 40);
  text("Distance: " + iDistance + " cm", 250, height - 40);

  if (iDistance > 40 || iDistance == 0) {
    text("Status: Out of Range", 500, height - 40);
  } else {
    text("Status: In Range", 500, height - 40);
  }

  textAlign(RIGHT);
  text("NASA Radar Simulation", width - 40, height - 40);
}
