// Term 5 - Session 03 - mosabeghe-ye sorat: davande-ye C++
void setup() {
  Serial.begin(115200);
  delay(2000);                       // forsat bede Serial Monitor baz shavad

  long count = 0;                    // jabe-ye int-e bozorg - in adad ja mikhahad!
  unsigned long start = millis();    // kornometr ra bezan!
  while (millis() - start < 1000) {
    count = count + 1;               // yek dor-e dige
  }

  Serial.print("C++: ");
  Serial.print(count);
  Serial.println(" dor dar 1 sanie");
}

void loop() {
  // mosabeghe yekbar bas ast
}
