#include <Stepper.h>
#include <Servo.h>

const int STEPS_PER_REV = 2048;
// Stepper IN1=8, IN2=12, IN3=10, IN4=11 (keeps pin 9 free for the servo)
Stepper myStepper(STEPS_PER_REV, 8, 10, 12, 11);

Servo myServo;
const int SERVO_PIN = 9;
int servoAngle = 90;

void setup() {
  Serial.begin(115200);
  myStepper.setSpeed(12);
  Serial.println("Arduino connected!");
  myServo.attach(SERVO_PIN);
  myServo.write(servoAngle);
}

void loop() {
  if (Serial.available() > 0) {
    char cmd = Serial.read();

    if (cmd == 'L') {
      myStepper.step(64);
    } else if (cmd == 'B') {
      myStepper.step(-64);
    } else if (cmd == 'R') {
      servoAngle = min(170, servoAngle + 8);
      myServo.write(servoAngle);
    } else if (cmd == 'F') {
      servoAngle = max(10, servoAngle - 8);
      myServo.write(servoAngle);
    }
  }
}