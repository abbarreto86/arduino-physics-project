#include <Wire.h>
#include <Adafruit_MPU6050.h>
#include <Adafruit_Sensor.h>

Adafruit_MPU6050 mpu;

void setup() {

  Serial.begin(9600);

  // Inicializa a comunicação I2C
  Wire.begin();

  // Inicializa o MPU6050
  if (!mpu.begin()) {
    Serial.println("MPU6050 nao encontrado!");
    while (1);
  }

  Serial.println("MPU6050 inicializado!");

  // Configura o acelerometro
  mpu.setAccelerometerRange(
    MPU6050_RANGE_2_G
  );

  // Configura o giroscopio
  mpu.setGyroRange(
    MPU6050_RANGE_250_DEG
  );

  // Configura o filtro
  mpu.setFilterBandwidth(
    MPU6050_BAND_21_HZ
  );
}

void loop() {

  sensors_event_t aceleracao;
  sensors_event_t giro;
  sensors_event_t temperatura;

  mpu.getEvent(
    &aceleracao,
    &giro,
    &temperatura
  );

  Serial.print("Aceleracao X: ");
  Serial.print(aceleracao.acceleration.x);

  Serial.print(" Y: ");
  Serial.print(aceleracao.acceleration.y);

  Serial.print(" Z: ");
  Serial.print(aceleracao.acceleration.z);

  Serial.println(" m/s^2");

  Serial.print("Giroscopio X: ");
  Serial.print(giro.gyro.x);

  Serial.print(" Y: ");
  Serial.print(giro.gyro.y);

  Serial.print(" Z: ");
  Serial.print(giro.gyro.z);

  Serial.println(" rad/s");

  Serial.print("Temperatura: ");
  Serial.print(temperatura.temperature);

  Serial.println(" C");

  Serial.println("----------------------");

  delay(100);
}