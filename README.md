   
# Vision-Guided 2D Position-Hold Simulator  
   
A tabletop robotics project exploring vision-guided position tracking and cable-driven movement using computer vision, Arduino, and stepper/servo actuators.  
   
The objective is to develop a system that detects the displacement of a lightweight cup using an overhead camera and attempts to return it to a predefined home position through motor-controlled cables.  
   
## Project Overview  
   
The system combines computer vision and physical actuation to experiment with closed-loop position control in a GPS-denied environment.  
   
An iPad streams live video to a laptop, where Python and OpenCV identify a colored marker attached to the cup. The software calculates the marker's displacement from a calibrated home coordinate and communicates with an Arduino Uno to control the motors.  
   
### System Architecture  
   
1. **Visual Tracking:** An iPad camera streams video to the laptop through an IP camera connection.  
2. **Object Detection:** OpenCV identifies a colored marker using HSV color thresholding.  
3. **Position Calibration:** The user establishes a home coordinate.  
4. **Displacement Calculation:** Python calculates horizontal and vertical displacement (DX/DY).  
5. **Motor Communication:** Python sends commands to an Arduino Uno through serial communication.  
6. **Physical Actuation:** A stepper motor and servo control two cable mechanisms intended to move the cup.  
   
## Hardware  
   
| Component | Purpose |  
|---|---|  
| Elegoo Uno R3 | Main microcontroller |  
| 28BYJ-48 Stepper Motor | Stepper-based cable actuator |  
| ULN2003 Driver | Stepper motor control |  
| SG90 Micro Servo | Limited-angle cable actuator |  
| iPad | Overhead camera |  
| Laptop | Computer vision and control processing |  
| Breadboard and jumper wires | Electrical connections |  
| Lightweight cup | Moving platform |  
| Colored circular marker | Visual tracking reference |  
| Sewing string | Initial cable prototype |  
   
## Software and Technologies  
   
- Python 3.13  
- OpenCV  
- NumPy  
- PySerial  
- Arduino IDE  
- Arduino C++  
- Git and GitHub  
   
## Repository Structure  
   
```text  
vision-guided-position-hold/  
│  
├── arduino/  
│   └── cup_hold.ino  
│  
├── python/  
│   ├── tracker.py  
│   ├── track_vdo.py  
│   ├── serial_test.py  
│   ├── integrated_test.py  
│   ├── position_hold.py  
│   └── color_picker.py  
│  
└── README.md  
```  
   
## Current Features  
   
- Live IP camera streaming  
- Colored marker detection using HSV thresholds  
- Object center coordinate detection  
- Home position calibration  
- Real-time DX/DY displacement calculation  
- Arduino serial communication over USB  
- Manual stepper motor control  
- Manual servo control  
- Live camera and detection mask visualization  
- Interactive HSV color threshold adjustment  
   
## Getting Started  
   
### 1. Requirements  
   
Install Python and the required libraries:  
   
```powershell  
pip install opencv-python numpy pyserial  
```  
   
### 2. Arduino Setup  
   
1. Open `arduino/cup_hold.ino` in Arduino IDE.  
2. Connect the Arduino Uno to the laptop.  
3. Select the Arduino Uno board.  
4. Select the appropriate serial port.  
5. Upload the program.  
   
### 3. Camera Configuration  
   
The project uses an IP camera stream.  
   
Update the `STREAM_URL` variable in the relevant Python scripts:  
   
```python  
STREAM_URL = "http://YOUR_IP_ADDRESS:PORT/video"  
```  
   
Use the actual stream URL provided by your camera application.  
   
### 4. Run the Integrated System  
   
Close Arduino Serial Monitor before running the Python program.  
   
From the repository root:  
   
```powershell  
python .\python\position_hold.py  
```  
   
### 5. Controls  
   
| Key | Function |  
|---|---|  
| H | Set home position |  
| L | Stepper forward |  
| B | Stepper backward |  
| R | Servo angle increase |  
| F | Servo angle decrease |  
| Q | Quit |  
   
## Electrical Connections  
   
### 28BYJ-48 / ULN2003  
   
| ULN2003 Pin | Arduino Pin |  
|---|---|  
| IN1 | D8 |  
| IN2 | D12 |  
| IN3 | D10 |  
| IN4 | D11 |  
   
### SG90 Servo  
   
| Servo Wire | Connection |  
|---|---|  
| Signal | Arduino D9 |  
| Red | External regulated 5V |  
| Brown/Black | Ground |  
   
The motor supply and Arduino must share a common ground.  
   
## Development Roadmap  
   
- [x] Arduino motor control  
- [x] Python environment setup  
- [x] OpenCV camera integration  
- [x] Colored marker detection  
- [x] Home coordinate calibration  
- [x] DX/DY displacement tracking  
- [x] Python-to-Arduino serial communication  
- [x] Manual motor control through integrated Python program  
- [x] IP camera integration  
- [ ] Physical spool construction  
- [ ] Servo cable mechanism construction  
- [ ] Motor mounting and workspace assembly  
- [ ] Cable tension and movement testing  
- [ ] Motor-to-position calibration  
- [ ] Closed-loop position control  
- [ ] Position-hold accuracy testing  
- [ ] Performance evaluation and documentation  
   
## Engineering Challenges  
   
Several mechanical and control challenges remain:  
   
- Compensating for the SG90 servo's limited angular travel.  
- Maintaining appropriate cable tension.  
- Preventing cable slippage and tangling.  
- Establishing a reliable relationship between motor movement and cup displacement.  
- Determining whether the two-actuator cable geometry can provide adequate two-dimensional control.  
- Reducing overshoot and oscillation during position correction.  
   
These challenges will be evaluated experimentally before implementing autonomous position holding.  
   
## Project Status  
   
**Current stage: Physical prototyping**  
   
The camera tracking, coordinate calibration, serial communication, and manual motor controls have been tested successfully.  
   
The physical cable mechanism and autonomous position-hold controller are still under development.  
   
## License  
   
This project is currently under development. License to be determined.  
