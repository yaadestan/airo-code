// Term 5 - Session 08 - Path A: eskelet-e "robat-e pishkhedmat-e khanegi" (C++)
// Milestone 1: compile + upload + tapesh-e ghalb (bazoo salam midahad, motor-ha sakat)
// pin-ha az pin-map-e sabet-e dore: L298N-e term 3 + servo rooye GPIO 13

// ---------- pin-ha ----------
const int ENA = 32;       // sorat-e motor-e chap (PWM)
const int IN1 = 26;       // motor-e chap - jolo
const int IN2 = 27;       // motor-e chap - aghab
const int IN3 = 14;       // motor-e rast - jolo
const int IN4 = 25;       // motor-e rast - aghab
const int ENB = 33;       // sorat-e motor-e rast (PWM)
const int S_LEFT = 34;    // sensor-e khat - chap
const int S_MID = 35;     // sensor-e khat - vasat
const int S_RIGHT = 36;   // sensor-e khat - rast
const int SERVO_PIN = 13; // bazoo-ye servo SG90 (T2 j8)

const int BLACK = 1;      // gharardad-e term 3: agar module-at barax bud, 0 kon

// ---------- servo ba PWM 50Hz (T2 j8 + ledc-e T5 j3) ----------
void servoWrite(int angle) {
  // 0..180 daraje -> duty-e 16-bit: 1638 (0.5ms) ta 7864 (2.4ms), hamun baze-ye T2 j8
  int duty = 1638 + angle * (7864 - 1638) / 180;
  ledcWrite(SERVO_PIN, duty);
}

void armCarry() {
  servoWrite(90);   // halat-e haml: sini terazoo, livan amn
}

void armServe() {
  // TODO (jalase 9): harekat-e NARAM be halat-e tahvil va bargasht
  Serial.println("TODO: armServe");
}

// ---------- motor-ha (block-e jalase 4 - jalase 9 por mishavad) ----------
void tank(float left, float right) {
  // TODO (jalase 9): har do charkh be jolo, har kodam ba sorat-e khodash (j4)
  // dar eskelet AMDAN khali ast: robot bi-barname harekat nakonad!
}

void stopMotors() {
  ledcWrite(ENA, 0);
  ledcWrite(ENB, 0);
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, LOW);
  digitalWrite(IN3, LOW);
  digitalWrite(IN4, LOW);
}

// ---------- maghz-e khat (PID-e jalase 4 - jalase 9 por mishavad) ----------
int errorFrom(bool l, bool m, bool r) {
  // TODO (jalase 9): hamun jadval-e jalase 4 (-2..+2)
  return 0;
}

void pidStep() {
  // TODO (jalase 9): P + I + D -> tank (block-e jalase 4)
}

bool atStation() {
  // emzaye 1-1-1-e term 3: har se sensor siah = istgah (navar-e arzi)
  bool l = digitalRead(S_LEFT) == BLACK;
  bool m = digitalRead(S_MID) == BLACK;
  bool r = digitalRead(S_RIGHT) == BLACK;
  return l && m && r;
}

void setup() {
  Serial.begin(115200);

  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);
  pinMode(IN3, OUTPUT);
  pinMode(IN4, OUTPUT);
  ledcAttach(ENA, 1000, 10);      // PWM-e sorat: 0..1023 (meghyas-e term 3)
  ledcAttach(ENB, 1000, 10);
  ledcAttach(SERVO_PIN, 50, 16);  // servo: 50Hz, 16-bit (T2 j8)

  pinMode(S_LEFT, INPUT);
  pinMode(S_MID, INPUT);
  pinMode(S_RIGHT, INPUT);

  stopMotors();   // ghanun-e aval: harekat faghat ba dastur!

  Serial.println("Path A skeleton: zende-am!");
  armCarry();
  delay(600);
  servoWrite(60);   // salam!
  delay(600);
  armCarry();
  Serial.println("test-e bazoo OK - Milestone 1 pass shod");
}

void loop() {
  // eskelet: faghat gozaresh, bedun-e harekat
  Serial.print("sensor-haye khat: ");
  Serial.print(digitalRead(S_LEFT));
  Serial.print(digitalRead(S_MID));
  Serial.print(digitalRead(S_RIGHT));
  if (atStation()) {
    Serial.print("  <- istgah! (1-1-1)");
  }
  Serial.println("");
  delay(500);
}
