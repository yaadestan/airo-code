// Term 5 - Session 03 - pelle-haye sorat: tabe + araye + for + ledc
// sim-keshi-e term 3: ENA=GPIO 32, IN1=GPIO 26, IN2=GPIO 27 (motor-e chap)
// robot rooye paye - charkh-ha dar hava! battery + GND-e moshtarak (ghavanin-e term 3)
const int ENA = 32;    // sorat (PWM)
const int IN1 = 26;    // jahat
const int IN2 = 27;

// darsad (0..100) -> duty (0..1023)
int percentToDuty(int percent) {
  return percent * 1023 / 100;
}

void motorForward(int percent) {
  digitalWrite(IN1, HIGH);
  digitalWrite(IN2, LOW);
  ledcWrite(ENA, percentToDuty(percent));
}

void motorStop() {
  ledcWrite(ENA, 0);
}

int steps[4] = {30, 50, 75, 100};    // pelle-haye sorat (darsad) - zir-e astane, motor rah nemioftad

void setup() {
  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);
  ledcAttach(ENA, 1000, 10);   // pin, frekans 1000Hz, deghat 10 bit -> 0..1023
  Serial.begin(115200);
}

void loop() {
  for (int i = 0; i < 4; i++) {
    Serial.println(steps[i]);
    motorForward(steps[i]);
    delay(2000);
  }
  motorStop();
  delay(3000);
}
