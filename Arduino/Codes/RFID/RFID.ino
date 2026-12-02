#include <SPI.h>
#include <MFRC522.h>

#define SS_PIN 10
#define RST_PIN 9

MFRC522 rfid(SS_PIN, RST_PIN);

void setup() {
  Serial.begin(9600);

  SPI.begin();
  rfid.PCD_Init();

  delay(100);

  Serial.println("==========================");
  Serial.println("DIAGNOSTICO RC522");
  Serial.println("==========================");

  byte versao = rfid.PCD_ReadRegister(MFRC522::VersionReg);

  Serial.print("Registro de versao: 0x");
  Serial.println(versao, HEX);

  if (versao == 0x00 || versao == 0xFF) {
    Serial.println("ERRO: RC522 nao respondeu.");
    Serial.println("Verifique alimentacao e fios SPI.");
  } else {
    Serial.println("RC522 respondeu ao Arduino!");
    Serial.println("Aproxime o cartao RFID.");
  }
}

void loop() {
  if (!rfid.PICC_IsNewCardPresent()) {
    return;
  }

  if (!rfid.PICC_ReadCardSerial()) {
    return;
  }

  Serial.print("Cartao detectado! UID: ");

  for (byte i = 0; i < rfid.uid.size; i++) {
    if (rfid.uid.uidByte[i] < 0x10)
      Serial.print("0");

    Serial.print(rfid.uid.uidByte[i], HEX);
    Serial.print(" ");
  }

  Serial.println();

  rfid.PICC_HaltA();
  rfid.PCD_StopCrypto1();
  delay(500);
}