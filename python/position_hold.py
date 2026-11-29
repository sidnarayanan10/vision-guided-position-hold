
import time
import cv2
import numpy as np
import serial

# Arduino connection
PORT = "COM11"
BAUD = 115200

# Phone camera stream
STREAM_URL = "http://192.168.68.65:8080/video"

# Color marker detection
lower_green = np.array([46, 144, 80])
upper_green = np.array([179, 255, 255])

arduino = None
cap = None

try:
    arduino = serial.Serial(PORT, BAUD, timeout=0.1)
    time.sleep(2)
    print("Arduino connected!")

    cap = cv2.VideoCapture(STREAM_URL)

    if not cap.isOpened():
        raise RuntimeError("Cannot access iPad camera stream.")

    home = None

    print("H = Set home")
    print("L/B = Stepper | R/F = Servo")
    print("Q = Quit")

    while True:
        ret, frame = cap.read()

        if not ret:
            print("Camera frame unavailable.")
            break

        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

        mask = cv2.inRange(
            hsv, lower_green, upper_green
        )

        mask = cv2.erode(mask, None, iterations=2)
        mask = cv2.dilate(mask, None, iterations=2)

        contours, _ = cv2.findContours(
            mask,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        center = None

        if contours:
            largest = max(contours, key=cv2.contourArea)

            if cv2.contourArea(largest) > 300:
                x, y, w, h = cv2.boundingRect(largest)
                center = (x + w // 2, y + h // 2)

                cv2.rectangle(
                    frame, (x, y), (x + w, y + h),
                    (0, 255, 0), 2
                )

                cv2.circle(
                    frame, center, 5, (0, 0, 255), -1
                )

        key = cv2.waitKey(1) & 0xFF

        if key == ord("h") and center is not None:
            home = center
            print("Home position:", home)

        elif key == ord("q"):
            break

        manual_cmds = {
            ord("l"): "L",
            ord("b"): "B",
            ord("r"): "R",
            ord("f"): "F"
        }

        if key in manual_cmds:
            cmd = manual_cmds[key]
            arduino.write(cmd.encode())
            print("Sent:", cmd)

        if home is not None:
            cv2.circle(frame, home, 7, (255, 0, 0), -1)

            if center is not None:
                dx = center[0] - home[0]
                dy = center[1] - home[1]

                cv2.putText(
                    frame,
                    f"DX: {dx} | DY: {dy}",
                    (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (255, 255, 255),
                    2
                )

        cv2.imshow("Integrated Position Hold Test", frame)
        cv2.imshow("Green Detection Mask", mask)

finally:
    if cap is not None:
        cap.release()

    cv2.destroyAllWindows()

    if arduino is not None and arduino.is_open:
        arduino.close()

    print("Connections closed.")
