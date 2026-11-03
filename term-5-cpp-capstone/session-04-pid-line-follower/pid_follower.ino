// Term 5 - Session 04 - donbal-konande-ye khat ba PID-e kamel
// P: javab be ALAN | I: jobran-e GOZASHTE | D: tormoz baraye AYANDE
// tartib-e tanzim: avval KP, bad KD-e kuchak, bad KI-e KHEYLI kuchak
// adad-ha male robot-e MAN hastand - adad-haye khodet ra ba protocol peyda kon!

// --- pin-ha: faghat az pin-map-e sabet-e dore ---
const int ENA = 32;   // sorat-e motor-e chap (PWM)
const int IN1 = 26;
const int IN2 = 27;
const int IN3 = 14;
const int IN4 = 25;
const int ENB = 33;   // sorat-e motor-e rast (PWM)

const int S_LEFT = 34;
const int S_MID = 35;
const int S_RIGHT = 36;

const int BLACK = 1;          // kalibrasion-e term 3: agar module-at barax bud 0 kon

// --- se voloom-e control ---
float KP = 150.0;             // ghadam-e 1: anghadr bala ke pich-e sanjaghi ra begirad
float KD = 600.0;             // ghadam-e 2: anghadr ke navasan-e mostaghim aram shavad
float KI = 0.4;               // ghadam-e 3: faghat agar robot yek-vari mimanad
const float MAX_I = 150.0;    // gire-ye kise-ye integral (zedd-e windup)

const int BASE = 550;         // sorat-e paye (0 ta 1023 - hamun range-ye term 3)
const int SEARCH_SPEED = 450; // charkhesh hangam-e jostojoo-ye khat-e gomshode
const int LOOP_MS = 10;       // zarban-e sabet: 100 bar dar sanie

// --- kalibrasion-e motor-ha (adad-haye term 3 jalase 4-e khodet) ---
const float FACTOR_LEFT = 0.94;
const float FACTOR_RIGHT = 1.0;

// --- hafeze-ye PID: bayad beyn-e zarban-haye loop zende bemanad -> birun az loop! ---
float integral = 0.0;
float lastError = 0.0;
bool finished = false;

// --- dashboard ---
long loopCount = 0;
unsigned long lastReport = 0;

void setup() {
  Serial.begin(115200);
  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);
  pinMode(IN3, OUTPUT);
  pinMode(IN4, OUTPUT);
  ledcAttach(ENA, 1000, 10);   // 10 bit -> duty az 0 ta 1023, mesl-e term 3
  ledcAttach(ENB, 1000, 10);
  pinMode(S_LEFT, INPUT);      // pin-haye 34/35/36 faghat-vorudi hastand
  pinMode(S_MID, INPUT);
  pinMode(S_RIGHT, INPUT);
  stopMotors();
  delay(2000);                 // 2 sanie vaght ke robot ra rooye khat bogzari
}

void loop() {
  if (finished) {
    return;                    // masir tamam shode - kari nadarim
  }

  bool l = (digitalRead(S_LEFT) == BLACK);
  bool m = (digitalRead(S_MID) == BLACK);
  bool r = (digitalRead(S_RIGHT) == BLACK);

  if (l && m && r) {
    // navar-e arzi-ye payan (term 3 jalase 8): halat-e khas avval!
    stopMotors();
    Serial.println("payan-e khat! zaman ra sabt kon.");
    finished = true;
    return;
  }

  if (!l && !m && !r) {
    // khat gom shod: kise-ye integral ra khali kon (windup!) va donbalash begard
    integral = 0.0;
    if (lastError > 0) {
      turnRight(SEARCH_SPEED);
    } else {
      turnLeft(SEARCH_SPEED);
    }
    delay(LOOP_MS);
    return;
  }

  float error = errorFrom(l, m, r);

  // --- ghalb-e PID: se harf, se hokm ---
  integral = clampF(integral + error, -MAX_I, MAX_I);  // I: kise-ye khatereh (ba gire)
  float derivative = error - lastError;                // D: sorat-e taghir-e khata
  lastError = error;

  float diff = KP * error + KI * integral + KD * derivative;
  tank(BASE + diff, BASE - diff);

  // --- dashboard: har sanie yek gozaresh ---
  loopCount = loopCount + 1;
  if (millis() - lastReport >= 1000) {
    Serial.print("error: ");
    Serial.print(error);
    Serial.print(" | loop dar sanie: ");
    Serial.println(loopCount);
    loopCount = 0;
    lastReport = millis();
  }

  delay(LOOP_MS);
}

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

float clampF(float value, float low, float high) {
  // hamun clamp-e term 3 - in bar ba type-haye C++
  if (value < low) {
    return low;
  }
  if (value > high) {
    return high;
  }
  return value;
}

void tank(float left, float right) {
  // har do charkh be jelo, har kodam ba sorat-e khodash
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
