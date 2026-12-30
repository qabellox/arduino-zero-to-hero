/*
  ============================================================================
  Arduino Zero to Hero  |  Grades Calculator (Arrays & Sorting)
  Original sketch : Day_29_Grades_Calculator/Day_29_Grades_Calculator.ino
  Day / module    : Day 29
  Stage           : 02-analog-pwm-serial   |   Difficulty: 3/5
  Target board    : Arduino UNO (or compatible)
  Concepts        : float arrays, bubble sort, min / max / average, Serial.parseFloat, input validation
  Libraries       : none (Arduino core only)
  ----------------------------------------------------------------------------
  Collects up to 25 grades over Serial, sorts them, then prints average, highest and lowest grade.
  Pin map         : none
  Full wiring guide and theory: see README.md in this folder.
  ============================================================================
*/
float grades[25];
int numGrades;
int i;
int j;  //for sorting only
float sum = 0.;
float average;
float maxGrade;
float minGrade;
String myPrompt;
float tmp;  // grades are float: an int temporary would truncate decimal parts

// ---------- setup(): runs once at power-on / reset ----------
void setup() {
  Serial.begin(9600);
}

// ---------- loop(): runs forever ----------
void loop() {
  // Reset variables for each run
  sum = 0;
  maxGrade = 0;
  minGrade = 100;  // Start with a high value

  Serial.println("How Many Grades? (Max 25)");

  // Wait for user input
  while (Serial.available() == 0) {
  }

  numGrades = Serial.parseInt();

  // Validate input
  if (numGrades <= 0 || numGrades > 25) {
    Serial.println("Invalid number! Please enter between 1 and 25.");
    return;
  }

  // Get grades from user
  for (i = 0; i < numGrades; i++) {
    myPrompt = "Please Input Grade #" + String(i + 1);
    Serial.println(myPrompt);

    // Wait for user input
    while (Serial.available() == 0) {
    }

    grades[i] = Serial.parseFloat();
  }

  Serial.println();
  Serial.println("Your Grades Are: ");

  //Sorting the grades in  assending order
  for (j = 0; j < numGrades - 1; j++) {
    for (i = 0; i < numGrades - j - 1; i++) {  // safe upper bound for grades[i + 1]
      tmp = grades[i];
      if (grades[i] < grades[i + 1]) {
        grades[i] = grades[i + 1];
        grades[i+1] = tmp;
      }
    }
  }
  // Calculate sum, max, and min
  for (i = 0; i < numGrades; i++) {
    Serial.println(grades[i]);

    // Add to sum
    sum += grades[i];

    // Find maximum grade
    if (i == 0 || grades[i] > maxGrade) {
      maxGrade = grades[i];
    }

    // Find minimum grade
    if (i == 0 || grades[i] < minGrade) {
      minGrade = grades[i];
    }
  }

  // Calculate average
  average = sum / numGrades;

  // Display results
  Serial.print("Average of Your Grades is: ");
  Serial.println(average);
  Serial.print("Highest Grade is: ");
  Serial.println(maxGrade);
  Serial.print("Lowest Grade is: ");
  Serial.println(minGrade);
}
