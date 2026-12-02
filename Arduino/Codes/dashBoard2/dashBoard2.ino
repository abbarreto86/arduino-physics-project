
void setup() {
  Serial.begin(9600);
  randomSeed(analogRead(A0));
}

void loop() {

  float temperatura = random(200, 350) / 10.0;
  float umidade = random(400, 800) / 10.0;
  float pressao = random(10000, 10300) / 10.0;
  float distancia = random(100, 500) / 10.0;
  float condutividade = random(300, 600);

  Serial.print("{");

  Serial.print("\"temperatura\":");
  Serial.print(temperatura);

  Serial.print(",\"umidade\":");
  Serial.print(umidade);

  Serial.print(",\"pressao\":");
  Serial.print(pressao);

  Serial.print(",\"distancia\":");
  Serial.print(distancia);

  Serial.print(",\"condutividade\":");
  Serial.print(condutividade);

  Serial.println("}");

  delay(500);
}
