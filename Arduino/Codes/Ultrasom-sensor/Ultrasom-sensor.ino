#include <Servo.h>

Servo meuServo;

const int servoPin = 9;

void setup() {
  meuServo.attach(servoPin);
}

void loop() {
  meuServo.write(0);
  delay(1000);

  meuServo.write(90);
  delay(1000);

  meuServo.write(180);
  delay(1000);
}