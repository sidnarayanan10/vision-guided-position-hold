
import serial
import time

PORT = "COM11"  # Change this to your Arduino COM port
BAUD = 115200

try:
    arduino = serial.Serial(PORT, BAUD, timeout=1)

    print("Connected to Arduino!")

    time.sleep(2)

    while True:
        command = input("Enter command (L/B/R/F or Q): ").strip().upper()

        if command == "Q":
            break

        if command in ["L", "B", "R", "F"]:
            arduino.write(command.encode())
            print("Sent:", command)
        else:
            print("Invalid command.")

    arduino.close()
    print("Connection closed.")

except serial.SerialException as error:
    print("Serial connection error:", error)
