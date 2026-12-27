// Term 5 - Session 10 - Path A: Milestone 3 - payedari (noskheye nahayi-e nemayesh)
// jadid nesbat be jalase 9: softStart (livan ja nakhorad), failsafe-e gom shodan-e
// khat (tavaghof-e amn bad az jostojoo-ye natije-nadade), gozaresh-e payan-e shift
// adad-haye pich-haye tanzim ra ba jadval-e daftarche-ye KHODET yeki kon!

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
const int SERVO_PIN = 13; // bazoo-ye servo SG90

const int BLACK = 1;      // gharardad-e term 3

// ---------- pich-haye tanzim (nahayi - az daftarche!) ----------
float KP = 120.0;             // adad-haye nahayi-e khodet!
float KD = 500.0;
float KI = 0.3;
const float MAX_I = 150.0;    // gire-ye kise-ye integral (j4)
const int BASE = 420;         // sorat-e paye ba livan
const int SEARCH_SPEED = 400; // jostojoo-ye khat-e gomshode (j4)
const int STATIONS = 2;       // tedad-e istgah-haye tahvil
const int BLIND_MS = 450;     // obur-e koor az navar bad az tahvil
const int LOOP_MS = 10;       // zarban-e sabet-e halghe (j4)
const int LOST_LIMIT = 300;   // ~3 sanie jostojoo (door-haye 10ms) -> tavaghof-e amn

int stationsDone = 0;
float integral = 0.0;
float lastError = 0.0;
int lostCount = 0;            // chand door ast hich sensori khat nemibinad?
unsigned long startMs = 0;    // shoroo-e shift (kernometr-e j3)
String state = "FOLLOW";      // FOLLOW / STATION / SAFE / DONE

// --- kalibrasion-e motor-ha (adad-haye term 3 jalase 4-e KHODET) ---
const float FACTOR_LEFT = 0.94;
const float FACTOR_RIGHT = 1.0;

// ---------- servo / bazoo ----------
void servoWrite(int angle) {
  // 0..180 daraje -> duty-e 16-bit: 1638 (0.5ms) ta 7864 (2.4ms), hamun baze-ye T2 j8
  int duty = 1638 + angle * (7864 - 1638) / 180;
  ledcWrite(SERVO_PIN, duty);
}

void armCarry() {
  servoWrite(90);   // halat-e haml: sini terazoo
}

void armServe() {
  // harekat-e NARAM: pele-pele, livan nariz!
  for (int a = 90; a >= 26; a = a - 2) {
    servoWrite(a);
    delay(25);
  }
  delay(1500);   // "befarmaid!"
  for (int a = 26; a <= 90; a = a + 2) {
    servoWrite(a);
    delay(25);
  }
}

// ---------- motor-ha (block-e jalase 4) ----------
float clampF(float value, float low, float high) {
  if (value < low) {
    return low;
  }
  if (value > high) {
    return high;
  }
  return value;
}

void tank(float left, float right) {
  digitalWrite(IN1, HIGH);
  digitalWrite(IN2, LOW);
  digitalWrite(IN3, HIGH);
  digitalWrite(IN4, LOW);
  ledcWrite(ENA, clampF(left * FACTOR_LEFT, 0, 1023));
  ledcWrite(ENB, clampF(right * FACTOR_RIGHT, 0, 1023));
}

void turnLeft(int speed) {
  digitalWrite(IN1, LOW);    // chap aghab
  digitalWrite(IN2, HIGH);
  digitalWrite(IN3, HIGH);   // rast jelo
  digitalWrite(IN4, LOW);
  ledcWrite(ENA, clampF(speed * FACTOR_LEFT, 0, 1023));
  ledcWrite(ENB, clampF(speed * FACTOR_RIGHT, 0, 1023));
}

void turnRight(int speed) {
  digitalWrite(IN1, HIGH);   // chap jelo
  digitalWrite(IN2, LOW);
  digitalWrite(IN3, LOW);    // rast aghab
  digitalWrite(IN4, HIGH);
  ledcWrite(ENA, clampF(speed * FACTOR_LEFT, 0, 1023));
  ledcWrite(ENB, clampF(speed * FACTOR_RIGHT, 0, 1023));
}

void stopMotors() {
  ledcWrite(ENA, 0);
  ledcWrite(ENB, 0);
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, LOW);
  digitalWrite(IN3, LOW);
  digitalWrite(IN4, LOW);
}

void softStart() {
  // narm rah bioft - livan ja nakhorad! (payedari-e j10)
  for (int s = 150; s <= BASE; s = s + 50) {
    tank(s, s);
    delay(40);
  }
}

// ---------- maghz-e khat (PID - block-e jalase 4) ----------
int errorFrom(bool l, bool m, bool r) {
  if (l && m) {
    return -1;
  }
  if (r && m) {
    return 1;
  }
  if (l) {
    return -2;
  }
  if (r) {
    return 2;
  }
  return 0;
}

void pidStep() {
  bool l = (digitalRead(S_LEFT) == BLACK);
  bool m = (digitalRead(S_MID) == BLACK);
  bool r = (digitalRead(S_RIGHT) == BLACK);

  if (!l && !m && !r) {
    // khat gom shod: kise khali + charkhesh be samt-e akharin khata (j4)
    integral = 0.0;
    if (lastError > 0) {
      turnRight(SEARCH_SPEED);
    } else {
      turnLeft(SEARCH_SPEED);
    }
    return;
  }

  float error = errorFrom(l, m, r);
  integral = clampF(integral + error, -MAX_I, MAX_I);
  float derivative = error - lastError;
  lastError = error;
  float diff = KP * error + KI * integral + KD * derivative;
  tank(BASE + diff, BASE - diff);
}

bool lineSeen() {
  // aya alan hade-aghal yek sensor khat ra mibinad?
  bool l = digitalRead(S_LEFT) == BLACK;
  bool m = digitalRead(S_MID) == BLACK;
  bool r = digitalRead(S_RIGHT) == BLACK;
  return l || m || r;
}

bool atStation() {
  // emzaye 1-1-1: har se sensor siah = istgah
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
  ledcAttach(ENA, 1000, 10);
  ledcAttach(ENB, 1000, 10);
  ledcAttach(SERVO_PIN, 50, 16);

  pinMode(S_LEFT, INPUT);
  pinMode(S_MID, INPUT);
  pinMode(S_RIGHT, INPUT);

  stopMotors();
  armCarry();

  Serial.println("check-list: battery? sini terazoo? khat tamiz? livan rooye sini?");
  for (int n = 5; n >= 1; n = n - 1) {
    Serial.println(n);
    delay(1000);
  }
  Serial.println("GO! shift-e pishkhedmat shoroo shod");
  startMs = millis();
  softStart();   // narm rah bioft
}

void loop() {
  if (state == "FOLLOW") {
    if (atStation()) {
      state = "STATION";
    } else {
      if (lineSeen()) {
        lostCount = 0;
      } else {
        lostCount = lostCount + 1;   // pidStep dar in halat khodesh migardad (j4)
      }
      if (lostCount > LOST_LIMIT) {
        state = "SAFE";              // failsafe: jostojoo natije nadad
      } else {
        pidStep();
      }
    }
  }
  else if (state == "STATION") {
    stopMotors();
    stationsDone = stationsDone + 1;
    Serial.print("istgah-e ");
    Serial.print(stationsDone);
    Serial.println(" -> tahvil-e livan");
    armServe();
    if (stationsDone >= STATIONS) {
      state = "DONE";
    } else {
      softStart();             // narm rah bioft (livan!)
      tank(BASE, BASE);        // KOOR az navar rad sho
      delay(BLIND_MS);
      integral = 0.0;
      lastError = 0.0;
      lostCount = 0;
      state = "FOLLOW";
    }
  }
  else if (state == "SAFE") {
    stopMotors();
    armCarry();
    Serial.println("khat gom shod - tavaghof-e amn. zamin va adad-haye tanzim ra check kon");
    while (true) {
      delay(1000);   // montazer-e reset - livan hanuz salem ast!
    }
  }
  else if (state == "DONE") {
    stopMotors();
    Serial.println("shift tamam! hame-ye istgah-ha service shodand");
    Serial.print("zaman-e shift: ");
    Serial.print((millis() - startMs) / 1000);
    Serial.println(" sanie");
    while (true) {
      delay(1000);
    }
  }
  delay(LOOP_MS);
}
