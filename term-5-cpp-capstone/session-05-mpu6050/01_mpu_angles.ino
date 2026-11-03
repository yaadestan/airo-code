// Term 5 - Session 05 - avvalin zavie-ha az MPU6050
// ketabkhane: MPU6050_light (az Library Manager - esm-e daghigh dar jozve)
#include <Wire.h>
#include <MPU6050_light.h>

MPU6050 mpu(Wire);

void setup() {
  Serial.begin(115200);
  Wire.begin();                 // I2C rooye pin-haye hamishegi: SDA=21, SCL=22
  int status = mpu.begin();     // plak-e 0x68 ra seda mizanad
  Serial.print("vaziat-e sensor (0 yani OK): ");
  Serial.println(status);
  while (status != 0) {
    // ghofl-e imeni: ta sensor peyda nashode jolotar naro
    // (sim-keshi ra check kon va dokme-ye RST ra bezan)
  }
  Serial.println("tekan nade... dare sefr-giri mikonad");
  delay(1000);
  mpu.calcOffsets();            // sefr-giri: halat-e alan yani "saf"
  Serial.println("amade!");
}

void loop() {
  mpu.update();                 // sensor ra bekhan va hesab-ha ra be-rooz kon
  Serial.print("zavie X: ");
  Serial.print(mpu.getAngleX());
  Serial.print(" | zavie Y: ");
  Serial.println(mpu.getAngleY());
  delay(200);
}
