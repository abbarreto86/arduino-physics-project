#include <Wire.h>
#include <Adafruit_BMP085.h>

Adafruit_BMP085 bmp;

void setup() {
  Serial.begin(9600);
  Wire.begin();

  Serial.println("Iniciando BMP180...");

  if (!bmp.begin()) {
    Serial.println("Sensor BMP180 nao encontrado!");
    while (1);
  }

  Serial.println("BMP180 conectado com sucesso!");
}

void loop() {

  // Leitura da temperatura
  float temperatura = bmp.readTemperature();

  // Leitura da pressao em Pa
  float pressao = bmp.readPressure();

  // Conversao para hPa
  float pressao_hPa = pressao / 100.0;

  // Estimativa de altitude
  float altitude = bmp.readAltitude();

  Serial.println("--------------------------");

  Serial.print("Temperatura: ");
  Serial.print(temperatura);
  Serial.println(" °C");

  Serial.print("Pressao: ");
  Serial.print(pressao);
  Serial.println(" Pa");

  Serial.print("Pressao: ");
  Serial.print(pressao_hPa);
  Serial.println(" hPa");

  Serial.print("Altitude estimada: ");
  Serial.print(altitude);
  Serial.println(" m");

  delay(2000);
}