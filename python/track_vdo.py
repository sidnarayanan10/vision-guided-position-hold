import time
import cv2
import numpy as np
import serial

PORT = "COM11"
BAUD = 115200
STREAM_URL = "http://192.168.68.65:8080/video"  # Replace with exact IPcam URL

DEADZONE_X = 20
DEADZONE_Y = 20
STEP_DELAY = 0.05  # Rate limit serial commands (seconds)

arduino = serial.Serial(PORT, BAUD, timeout=0.1)
time.sleep(2)
print("Arduino connected!")

cap = cv2.VideoCapture(STREAM_URL)
if not cap.isOpened():
    print("Cannot access phone camera stream.")
    arduino.close()
    exit()

lower_green = np.array([35, 80, 80])
upper_green = np.array([85, 255, 255])

home = None
auto_track = False
last_cmd_time = 0.0

print("H = Set home | A = Toggle Auto-Track | L/B = Stepper | R/F = Servo | Q = Quit")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, lower_green, upper_green)
    mask = cv2.erode(mask, None, iterations=2)
    mask = cv2.dilate(mask, None, iterations=2)

    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    center = None

    if contours:
        largest = max(contours, key=cv2.contourArea)
        if cv2.contourArea(largest) > 300:
            x, y, w, h = cv2.boundingRect(largest)
            center = (x + w // 2, y + h // 2)
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.circle(frame, center, 5, (0, 0, 255), -1)

    key = cv2.waitKey(1) & 0xFF
    if key == ord("h") and center is not None:
        home = center
        print("Home:", home)
    elif key == ord("a"):
        auto_track = not auto_track
        print("Auto-Track:", "ON" if auto_track else "OFF")
    elif key == ord("q"):
        break

    manual_cmds = {ord("l"): "L", ord("b"): "B", ord("r"): "R", ord("f"): "F"}
    if key in manual_cmds:
        cmd = manual_cmds[key]
        arduino.write(cmd.encode())
        print("Sent (manual):", cmd)

    if home is not None:
        cv2.circle(frame, home, 7, (255, 0, 0), -1)
        if center is not None:
            dx = center[0] - home[0]
            dy = center[1] - home[1]
            cv2.putText(
                frame,
                f"DX: {dx} | DY: {dy} | AUTO: {'ON' if auto_track else 'OFF'}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 255),
                2,
            )

            now = time.monotonic()
            if auto_track and (now - last_cmd_time) >= STEP_DELAY:
                cmd = None
                if dx > DEADZONE_X:
                    cmd = "R"
                elif dx < -DEADZONE_X:
                    cmd = "L"
                elif dy > DEADZONE_Y:
                    cmd = "F"
                elif dy < -DEADZONE_Y:
                    cmd = "B"

                if cmd is not None:
                    arduino.write(cmd.encode())
                    last_cmd_time = now

    cv2.imshow("Integrated Position Hold Test", frame)
    cv2.imshow("Green Detection Mask", mask)

cap.release()
cv2.destroyAllWindows()
arduino.close()
