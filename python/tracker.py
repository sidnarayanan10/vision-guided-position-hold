
import cv2
import numpy as np

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not access webcam.")
    exit()

lower_green = np.array([35, 80, 80])
upper_green = np.array([85, 255, 255])

home = None

print("Press H to set home position.")
print("Press Q to quit.")

while True:
    ret, frame = cap.read()

    if not ret:
        break

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, lower_green, upper_green)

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
                frame,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                2
            )

            cv2.circle(frame, center, 5, (0, 0, 255), -1)

    key = cv2.waitKey(1) & 0xFF

    if key == ord("h") and center is not None:
        home = center
        print(f"\nHome position set: {home}")

    elif key == ord("q"):
        break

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

    cv2.imshow("Position Hold Calibration", frame)
    cv2.imshow("Green Detection Mask", mask)

cap.release()
cv2.destroyAllWindows()
