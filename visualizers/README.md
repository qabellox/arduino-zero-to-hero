# Serial radar visualizers (Processing)

Companion desktop sketches for `Day_23_Radar` and `Hackathon-2`. Both Arduino sketches print `angle,distance.` over Serial at 9600 baud; these Processing sketches read that stream and draw a sweeping radar display.

## How to run

1. Compile and upload `Day_23_Radar` (or `Hackathon-2`) to your Arduino and leave it connected by USB.
2. Close the Arduino Serial Monitor (only one program can hold the COM port).
3. Open `Radar_Processing_Visual.pde` (or `Visual_Radar.pde`) in Processing 4 with the **Processing Serial** library installed.
4. Change `"COM3"` in `setup()` to your Arduino's port (Tools → Port in Arduino IDE).
5. Run the sketch. You should see a green sweep and red blips for objects within 40 cm.

`sketch.properties` belongs to `Visual_Radar.pde` (Processing 4 project metadata).
