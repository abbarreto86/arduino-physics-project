const int eixoX = A0;
const int eixoY = A1;
const int botao = 2;

void setup() {
  Serial.begin(9600);

  pinMode(botao, INPUT_PULLUP);
}

void loop() {

  int valorX = analogRead(eixoX);
  int valorY = analogRead(eixoY);

  int estadoBotao = digitalRead(botao);

  Serial.print("X: ");
  Serial.print(valorX);

  Serial.print(" | Y: ");
  Serial.print(valorY);

  Serial.print(" | Botao: ");

  if (estadoBotao == LOW) {
    Serial.println("PRESSIONADO");
  } else {
    Serial.println("SOLTO");
  }

  delay(100);
}