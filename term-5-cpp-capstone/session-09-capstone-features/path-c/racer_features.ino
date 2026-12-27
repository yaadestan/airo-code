// Term 5 - Session 09 - Path C: Milestone 2 - ghabeliat-ha
// F1: randan ba gooshi (protocol-e tak-harfi j6)   F2: halat-e khodran PID (block-e j4)
// F3: alarm-e taadol ba MPU6050 (block-e j5)
// dars-e bozorg-e emrooz: hich WHILE-e block-konande! har door-e loop faghat YEK ghadam

#include <BLEDevice.h>
#include <BLEServer.h>
#include <BLE2902.h>
#include <Wire.h>
#include <MPU6050_light.h>

// --- UUID-haye standard-e "Nordic UART" (jalase 6) ---
#define SERVICE_UUID "6E400001-B5A3-F393-E0A9-E50E24DCCA9E"
#define RX_UUID      "6E400002-B5A3-F393-E0A9-E50E24DCCA9E"
#define TX_UUID      "6E400003-B5A3-F393-E0A9-E50E24DCCA9E"

BLECharacteristic *rxChar;   // keshoo-ye farman-haye gooshi (jalase 6)
BLECharacteristic *txChar;   // keshoo-ye javab-haye ma

MPU6050 mpu(Wire);           // ketabkhane-ye MPU6050_light (jalase 5)

// ---------- pin-ha (pin-map-e sabet) ----------
const int ENA = 32;     // sorat-e motor-e chap (PWM)
const int IN1 = 26;     // motor-e chap - jolo
const int IN2 = 27;     // motor-e chap - aghab
const int IN3 = 14;     // motor-e rast - jolo
const int IN4 = 25;     // motor-e rast - aghab
const int ENB = 33;     // sorat-e motor-e rast (PWM)
const int S_LEFT = 34;  // sensor-e khat - chap
const int S_MID = 35;   // sensor-e khat - vasat
const int S_RIGHT = 36; // sensor-e khat - rast
const int BUZZER = 4;   // boogh-e hoshdar (tanzim-e jalase 5)

const int BLACK = 1;    // gharardad-e term 3

// ---------- pich-haye tanzim ----------
int speeds[] = {400, 600, 850};   // araye (T5 j3): dande-haye 1 / 2 / 3
int gear = 1;                     // index-e dande (0..2) -> shoroo ba dande 2
float KP = 150.0;                 // adad-haye khodet az jalase 4!
float KD = 600.0;
float KI = 0.4;
const float MAX_I = 150.0;        // gire-ye kise-ye integral (j4)
const int BASE = 550;             // sorat-e paye-ye khodran (j4)
const int SEARCH_SPEED = 450;     // jostojoo-ye khat-e gomshode (j4)
const float TILT_LIMIT = 35.0;    // daraje: robot-e motaharrek larzesh darad (j5: 25 bood)

// --- kalibrasion-e motor-ha (adad-haye term 3 jalase 4-e KHODET) ---
const float FACTOR_LEFT = 0.94;
const float FACTOR_RIGHT = 1.0;

String mode = "MANUAL";           // MANUAL / AUTO / TILT (mashin-e halat - term 3 j6)
float integral = 0.0;
float lastError = 0.0;
unsigned long lastTiltCheck = 0;  // type-e kernometr-e millis (jalase 3)

// --- vaghti ertebat-e gooshi ghat shavad (in ham "ghete-ye amade" ast) ---
void stopMotors();   // moarefi-ye zoodhengam: matn-e tabe payin-tar ast

class AiroEvents : public BLEServerCallbacks {
  public:
  void onDisconnect(BLEServer *server) {
    if (mode == "AUTO") {
      mode = "MANUAL";            // khodran ham khamush
    }
    stopMotors();                 // ertebat raft -> motor-ha ist!
    server->startAdvertising();   // dobare jar bezan: "man injam!"
  }
};

// ---------- block-e BLE (copy az jalase 6) ----------
void bleSetup() {
  BLEDevice::init("AIRO-RACER");
  BLEServer *server = BLEDevice::createServer();
  server->setCallbacks(new AiroEvents());
  BLEService *service = server->createService(SERVICE_UUID);
  rxChar = service->createCharacteristic(RX_UUID,
      BLECharacteristic::PROPERTY_WRITE | BLECharacteristic::PROPERTY_WRITE_NR);
  txChar = service->createCharacteristic(TX_UUID, BLECharacteristic::PROPERTY_NOTIFY);
  txChar->addDescriptor(new BLE2902());
  service->start();
  server->getAdvertising()->start();
}

char bleRead() {
  // sar zadan be keshoo-ye RX (jalase 6): akharin harf ya 0
  String v = rxChar->getValue();
  if (v.length() > 0) {
    rxChar->setValue("");
    return v.charAt(0);
  }
  return 0;
}

void bleSend(String msg) {
  txChar->setValue(msg);
  txChar->notify();
}

// ---------- block-e MPU6050 (copy az jalase 5) ----------
void mpuSetup() {
  Wire.begin();   // SDA=21 SCL=22
  int status = mpu.begin();
  Serial.print("vaziat-e MPU (0 yani OK): ");
  Serial.println(status);
  while (status != 0) {
  }
  Serial.println("tekan nade... sefr-giri (robot SAF bashad!)");
  delay(1000);
  mpu.calcOffsets();
}

// ---------- motor-ha (block-e jalase 4 + aghab az jalase 6) ----------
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
  // har do charkh be jolo, har kodam ba sorat-e khodash (j4)
  digitalWrite(IN1, HIGH);
  digitalWrite(IN2, LOW);
  digitalWrite(IN3, HIGH);
  digitalWrite(IN4, LOW);
  ledcWrite(ENA, clampF(left * FACTOR_LEFT, 0, 1023));
  ledcWrite(ENB, clampF(right * FACTOR_RIGHT, 0, 1023));
}

void back(int speed) {
  // hamun back-e jalase 6, in bar ba sorat-e dande
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, HIGH);
  digitalWrite(IN3, LOW);
  digitalWrite(IN4, HIGH);
  ledcWrite(ENA, clampF(speed * FACTOR_LEFT, 0, 1023));
  ledcWrite(ENB, clampF(speed * FACTOR_RIGHT, 0, 1023));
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
  // manfi = chap, mosbat = rast (j4)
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
  integral = clampF(integral + error, -MAX_I, MAX_I);
  float derivative = error - lastError;
  lastError = error;
  float diff = KP * error + KI * integral + KD * derivative;
  tank(BASE + diff, BASE - diff);
}

// ---------- boogh (tanzim-e jalase 5) ----------
void beep(int times) {
  for (int i = 0; i < times; i = i + 1) {
    ledcWriteTone(BUZZER, 988);
    delay(120);
    ledcWriteTone(BUZZER, 0);
    delay(80);
  }
}

// ---------- protocol-e farman (jalase 6) - horuf-e kuchak ham OK ----------
void handleCommand(char c) {
  if (mode == "TILT" && c != 'S' && c != 's') {
    bleSend("aval robot ra saf kon, bad S bezan!\n");
    return;
  }
  int spd = speeds[gear];
  if (c == 'F' || c == 'f') { mode = "MANUAL"; tank(spd, spd); }
  else if (c == 'B' || c == 'b') { mode = "MANUAL"; back(spd); }
  else if (c == 'L' || c == 'l') { mode = "MANUAL"; turnLeft(spd); }
  else if (c == 'R' || c == 'r') { mode = "MANUAL"; turnRight(spd); }
  else if (c == 'S' || c == 's') { stopMotors(); mode = "MANUAL"; bleSend("stop\n"); }
  else if (c == '1') { gear = 0; bleSend("dande 1\n"); }
  else if (c == '2') { gear = 1; bleSend("dande 2\n"); }
  else if (c == '3') { gear = 2; bleSend("dande 3\n"); }
  else if (c == 'A' || c == 'a') {
    integral = 0.0;
    lastError = 0.0;
    mode = "AUTO";
    bleSend("khodran ON - PID donbal-e khat\n");
  }
  else if (c == 'M' || c == 'm') {
    stopMotors();
    mode = "MANUAL";
    bleSend("dasti ON\n");
  }
}

// ---------- alarm-e taadol (block-e jalase 5) ----------
void checkTilt() {
  float ax = mpu.getAngleX();
  float ay = mpu.getAngleY();
  if (abs(ax) > TILT_LIMIT || abs(ay) > TILT_LIMIT) {
    stopMotors();
    if (mode != "TILT") {   // faghat lahze-ye vorood: se boogh, na dar har check
      mode = "TILT";
      Serial.println("KHATAR! kaj shodam");
      bleSend("KHATAR: kaj shodam! saf kon va S bezan\n");
      beep(3);
    }
  }
}

void setup() {
  Serial.begin(115200);

  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);
  pinMode(IN3, OUTPUT);
  pinMode(IN4, OUTPUT);
  ledcAttach(ENA, 1000, 10);
  ledcAttach(ENB, 1000, 10);
  ledcAttach(BUZZER, 880, 10);
  ledcWriteTone(BUZZER, 0);

  pinMode(S_LEFT, INPUT);
  pinMode(S_MID, INPUT);
  pinMode(S_RIGHT, INPUT);

  stopMotors();
  mpuSetup();
  bleSetup();
  beep(2);
  Serial.println("Path C features: amade! F/B/L/R/S + 1/2/3 + A/M");
}

void loop() {
  mpu.update();   // ghalb-e ketabkhane-ye MPU: har door (jalase 5)

  if (Serial.available() > 0) {
    handleCommand(Serial.read());   // rah-e test-e bi-gooshi (jalase 6)
  }
  char c = bleRead();
  if (c != 0) {
    handleCommand(c);   // farman hamin lahze - loop hich vaght gir nemikonad
  }

  if (mode == "AUTO") {
    pidStep();          // faghat YEK ghadam PID dar har door-e loop
  }

  if (millis() - lastTiltCheck > 100) {
    lastTiltCheck = millis();
    checkTilt();
  }

  delay(10);
}
