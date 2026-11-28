
import cv2
import numpy as np

STREAM_URL = "http://192.168.68.65:8080/video"

cap = cv2.VideoCapture(STREAM_URL)

if not cap.isOpened():
    print("Cannot access camera stream.")
    exit()

cv2.namedWindow("HSV Controls")

def nothing(x):
    pass

# HSV sliders
cv2.createTrackbar("H Min", "HSV Controls", 35, 179, nothing)
cv2.createTrackbar("H Max", "HSV Controls", 85, 179, nothing)
cv2.createTrackbar("S Min", "HSV Controls", 80, 255, nothing)
cv2.createTrackbar("S Max", "HSV Controls", 255, 255, nothing)
cv2.createTrackbar("V Min", "HSV Controls", 80, 255, nothing)
cv2.createTrackbar("V Max", "HSV Controls", 255, 255, nothing)

while True:
    ret, frame = cap.read()

    if not ret:
        break

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    h_min = cv2.getTrackbarPos("H Min", "HSV Controls")
    h_max = cv2.getTrackbarPos("H Max", "HSV Controls")
    s_min = cv2.getTrackbarPos("S Min", "HSV Controls")
    s_max = cv2.getTrackbarPos("S Max", "HSV Controls")
    v_min = cv2.getTrackbarPos("V Min", "HSV Controls")
    v_max = cv2.getTrackbarPos("V Max", "HSV Controls")

    lower = np.array([h_min, s_min, v_min])
    upper = np.array([h_max, s_max, v_max])

    mask = cv2.inRange(hsv, lower, upper)

    cv2.imshow("Camera", frame)
    cv2.imshow("Detected Color", mask)

    print(
        f"\rLower: {lower} | Upper: {upper}",
        end=""
    )

    if cv2.waitKey(1) & 0xFF == ord("q"):
        print("\nFinal HSV values:")
        print("lower_green =", lower)
        print("upper_green =", upper)
        break

cap.release()
cv2.destroyAllWindows()
