const int sensorAnalogico = A0;
const int sensorDigital = 2;

void setup() {

  Serial.begin(9600);

  pinMode(sensorDigital, INPUT);
}

void loop() {

  int valorAnalogico = analogRead(sensorAnalogico);
  int valorDigital = digitalRead(sensorDigital);

  Serial.print("Analogico: ");
  Serial.print(valorAnalogico);

  Serial.print(" | Digital: ");
  Serial.println(valorDigital);

  delay(200);
}