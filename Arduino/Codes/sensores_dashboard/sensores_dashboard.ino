// Exemplo: envia millis + 3 canais analógicos em CSV pela serial.
// Formato:  t_ms,canal1,canal2,canal3
// Adapte os nomes do cabeçalho e as leituras aos seus sensores.

const unsigned long PERIODO_MS = 100;   // 10 amostras/s
unsigned long ultimo = 0;

void setup() {
  Serial.begin(115200);
  // Cabeçalho: linha iniciada por '#'. A 1ª coluna (tempo) é ignorada como canal.
  Serial.println(F("#t_ms,Temperatura (C),Luminosidade (V),Potenciometro (V)"));
}

void loop() {
  unsigned long agora = millis();
  if (agora - ultimo >= PERIODO_MS) {
    ultimo += PERIODO_MS;

    float temp = analogRead(A0) * 5.0 / 1023.0 * 100.0;  // ex.: LM35 (10 mV/°C)
    float luz  = analogRead(A1) * 5.0 / 1023.0;          // ex.: divisor com LDR
    float pot  = analogRead(A2) * 5.0 / 1023.0;          // ex.: potenciômetro

    Serial.print(agora);  Serial.print(',');
    Serial.print(temp, 2); Serial.print(',');
    Serial.print(luz, 3);  Serial.print(',');
    Serial.println(pot, 3);
  }
}
