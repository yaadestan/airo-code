// Term 5 - Session 03 - jabe-abzar-e C++: for, tabe ba type, araye
// darsad (0..100) -> duty (0..1023)
int percentToDuty(int percent) {
  return percent * 1023 / 100;    // zarb aval, taghsim bad! (dam-e taghsim-e sahih)
}

int steps[4] = {25, 50, 75, 100};    // ghafase-ye 4 khane az jens-e int

void setup() {
  Serial.begin(115200);
  delay(2000);

  // 1) for-e se ghesmati
  for (int i = 1; i <= 5; i = i + 1) {
    Serial.println(i);
  }
  Serial.println("payan!");

  // 2) tabe ba type-e bazgashti
  Serial.println(percentToDuty(50));    // 511

  // 3) araye + for (joft-e hamishegi)
  for (int i = 0; i < 4; i++) {
    Serial.println(steps[i]);
  }
}

void loop() {
}
