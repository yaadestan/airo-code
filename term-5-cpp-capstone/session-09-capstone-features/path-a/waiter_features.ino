// Term 5 - Session 09 - Path A: Milestone 2 - ghabeliat-ha
// F1: PID-e narm baraye haml-e livan (block-e jalase 4)   F2: charkhe-ye tahvil dar istgah
// dars-e bozorg-e emrooz: bad az tahvil, KOOR az navar rad sho (dars-e term 3 j11!)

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

// ---------- pich-haye tanzim ----------
float KP = 120.0;             // az adad-haye jalase 4 shoroo kon, baraye livan kamtar
float KD = 500.0;             // tormoz-e larzesh (j4)
float KI = 0.3;               // faghat agar robot yek-vari mimanad (j4)
const float MAX_I = 150.0;    // gire-ye kise-ye integral - zedd-e windup (j4)
const int BASE = 420;         // sorat-e paye: ba livan aramtar az hamishe!
const int SEARCH_SPEED = 400; // charkhesh-e aram hangam-e gom shodan-e khat (j4)
const int STATIONS = 2;       // tedad-e istgah-haye tahvil dar masir
const int BLIND_MS = 450;     // bad az tahvil: in-ghadr koor jolo boro ta az navar rad shi
const int LOOP_MS = 10;       // zarban-e sabet-e halghe (j4)

// --- kalibrasion-e motor-ha (adad-haye term 3 jalase 4-e KHODET) ---
const float FACTOR_LEFT = 0.94;
const float FACTOR_RIGHT = 1.0;

int stationsDone = 0;      // chand istgah service shod?
float integral = 0.0;
float lastError = 0.0;
String state = "FOLLOW";   // mashin-e halat (term 3 j6): FOLLOW / STATION / DONE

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
  // harekat-e NARAM: pele-pele, livan nariz! (halghe-ye for - T5 j3)
  for (int a = 90; a >= 26; a = a - 2) {
    servoWrite(a);
    delay(25);
  }
  delay(1500);   // "befarmaid!" - mekas baraye bardashtan
  for (int a = 26; a <= 90; a = a + 2) {
    servoWrite(a);
    delay(25);
  }
}

// ---------- motor-ha (block-e jalase 4) ----------
float clampF(float value, float low, float high) {
  // hamun clamp-e term 3 - in bar ba type-haye C++ (j4)
  if (value < low) {
    return low;
  }
  if (value > high) {
    return high;
  }
  return value;
}

void tank(float left, float right) {
  // har do charkh be jolo, har kodam ba sorat-e khodash (j4)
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

// ---------- maghz-e khat (PID - block-e jalase 4) ----------
int errorFrom(bool l, bool m, bool r) {
  // hamun jadval-e term 3 jalase 9: manfi = chap, mosbat = rast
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
    // khat gom shod: kise-ye integral khali + charkhesh be samt-e akharin khata (j4)
    integral = 0.0;
    if (lastError > 0) {
      turnRight(SEARCH_SPEED);
    } else {
      turnLeft(SEARCH_SPEED);
    }
    return;
  }

  float error = errorFrom(l, m, r);
  integral = clampF(integral + error, -MAX_I, MAX_I);  // I: kise ba gire (j4)
  float derivative = error - lastError;                // D (j4)
  lastError = error;
  float diff = KP * error + KI * integral + KD * derivative;
  tank(BASE + diff, BASE - diff);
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

  stopMotors();
  armCarry();

  Serial.println("livan ra rooye sini bogzar; robot ra sar-e khat...");
  for (int n = 5; n >= 1; n = n - 1) {   // shomaresh-e makoos (term 3)
    Serial.println(n);
    delay(1000);
  }
  Serial.println("GO! pishkhedmat dar khedmat ast");
}

void loop() {
  if (state == "FOLLOW") {
    if (atStation()) {
      state = "STATION";
    } else {
      pidStep();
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
      tank(BASE, BASE);        // KOOR az navar rad sho - jashn-e zoodras mamnu!
      delay(BLIND_MS);
      integral = 0.0;          // PID ra tamiz shoroo kon
      lastError = 0.0;
      state = "FOLLOW";
    }
  }
  else if (state == "DONE") {
    stopMotors();
    Serial.println("shift tamam! hame-ye istgah-ha service shodand");
    while (true) {
      delay(1000);   // payan - ta reset-e badi
    }
  }
  delay(LOOP_MS);
}
