// Term 5 - Session 05 - negahban-e jabe: azhir-e kaj-shodan
// agar zavie az had gozasht -> azhir GHOFL mishavad ta dokme reset shavad
#include <Wire.h>
#include <MPU6050_light.h>

MPU6050 mpu(Wire);

const int BUZZER = 4;
const int BUTTON = 32;           // pull-up-e dakheli: feshorde = 0
const float TILT_LIMIT = 25.0;   // daraje - kamtar koni hassas-tar mishavad

bool alarmOn = false;            // motaghayyer-e vaziat (hamun state-e term 1!)

void setup() {
  Serial.begin(115200);
  pinMode(BUTTON, INPUT_PULLUP);
  ledcAttach(BUZZER, 880, 10);
  ledcWriteTone(BUZZER, 0);      // frekans-e 0 yani sokut
  Wire.begin();
  int status = mpu.begin();
  Serial.print("vaziat-e sensor (0 yani OK): ");
  Serial.println(status);
  while (status != 0) {
  }
  Serial.println("tekan nade... sefr-giri");
  delay(1000);
  mpu.calcOffsets();
  Serial.println("negahban roshan ast. jabe ra saf bogzar!");
}

void loop() {
  mpu.update();
  float ax = mpu.getAngleX();
  float ay = mpu.getAngleY();

  if (abs(ax) > TILT_LIMIT || abs(ay) > TILT_LIMIT) {
    if (alarmOn == false) {
      Serial.println("KAJ SHOD! azhir roshan.");
    }
    alarmOn = true;              // ghofl: ta dokme-ye reset, khamush nemishavad
  }

  if (alarmOn) {
    siren();
  }

  if (digitalRead(BUTTON) == 0) {
    alarmOn = false;
    ledcWriteTone(BUZZER, 0);
    Serial.println("reset shod. negahban dobare gush-be-zang ast.");
  }

  delay(20);
}

void siren() {
  // do nut-e motenaveb = seda-ye azhir (hamun PWM-e buzzer-e term 1)
  ledcWriteTone(BUZZER, 988);
  delay(150);
  ledcWriteTone(BUZZER, 659);
  delay(150);
}
