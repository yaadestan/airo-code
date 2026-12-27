// Term 5 - Session 08 - Path C: eskelet-e "robat-e mosabeghe-i BLE" (C++)
// Milestone 1: gooshi vasl mishavad (echo) + zaviye-ye MPU chap mishavad + motor-ha sakat
// block-haye BLE (jalase 6) va MPU (jalase 5) hamun "ghete-haye amade"-ye khodat hastand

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

MPU6050 mpu(Wire);           // hamun ketabkhane-ye MPU6050_light-e jalase 5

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

// --- vaghti ertebat-e gooshi ghat shavad (in ham "ghete-ye amade" ast) ---
void stopMotors();   // moarefi-ye zoodhengam: matn-e tabe payin-tar ast

class AiroEvents : public BLEServerCallbacks {
  public:
  void onDisconnect(BLEServer *server) {
    stopMotors();                 // ertebat raft -> motor-ha ist!
    server->startAdvertising();   // dobare jar bezan: "man injam!"
  }
};

// ---------- block-e BLE (copy az jalase 6 - esm-e jadid: AIRO-RACER) ----------
void bleSetup() {
  BLEDevice::init("AIRO-RACER");   // esm-e jadid ke ba robot-e jalase 6 eshtebah nashavad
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
    rxChar->setValue("");   // keshoo ra khali kon baraye farman-e badi
    return v.charAt(0);
  }
  return 0;
}

void bleSend(String msg) {
  // javab be gooshi: dar keshoo-ye TX bogzar va khabar bede (jalase 6)
  txChar->setValue(msg);
  txChar->notify();
}

// ---------- block-e MPU6050 (copy az jalase 5) ----------
void mpuSetup() {
  Wire.begin();   // SDA=21 SCL=22 (hamun I2C-e term 2)
  int status = mpu.begin();
  Serial.print("vaziat-e MPU (0 yani OK): ");
  Serial.println(status);
  while (status != 0) {
  }
  Serial.println("tekan nade... sefr-giri (robot SAF bashad!)");
  delay(1000);
  mpu.calcOffsets();
}

// ---------- motor-ha: placeholder ----------
void tank(float left, float right) {
  // TODO (jalase 9): block-e jalase 4
  // dar eskelet AMDAN khali ast: robot bi-farman harekat nakonad!
}

void stopMotors() {
  ledcWrite(ENA, 0);
  ledcWrite(ENB, 0);
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, LOW);
  digitalWrite(IN3, LOW);
  digitalWrite(IN4, LOW);
}

void handleCommand(char c) {
  // TODO (jalase 9): protocol-e kamel (F/B/L/R/S + 1/2/3 + A/M)
  Serial.print("farman resid: ");
  Serial.println(c);
  bleSend(String("fahmidam: ") + c + "\n");
}

void beep(int times) {
  for (int i = 0; i < times; i = i + 1) {
    ledcWriteTone(BUZZER, 988);   // boogh (hamun ledcWriteTone-e jalase 5)
    delay(120);
    ledcWriteTone(BUZZER, 0);     // sokut
    delay(80);
  }
}

unsigned long lastReport = 0;   // type-e kernometr-e millis (jalase 3)

void setup() {
  Serial.begin(115200);

  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);
  pinMode(IN3, OUTPUT);
  pinMode(IN4, OUTPUT);
  ledcAttach(ENA, 1000, 10);    // PWM-e sorat: 0..1023 (meghyas-e term 3)
  ledcAttach(ENB, 1000, 10);
  ledcAttach(BUZZER, 880, 10);  // hamun tanzim-e azhir-e jalase 5
  ledcWriteTone(BUZZER, 0);     // sokut

  pinMode(S_LEFT, INPUT);
  pinMode(S_MID, INPUT);
  pinMode(S_RIGHT, INPUT);

  stopMotors();   // ghanun-e aval: harekat faghat ba farman!

  mpuSetup();
  bleSetup();
  beep(2);
  Serial.println("Path C skeleton: zende-am! esm-e BLE: AIRO-RACER");
}

void loop() {
  mpu.update();   // ghalb-e ketabkhane-ye MPU: har door bezan (jalase 5)

  if (Serial.available() > 0) {
    handleCommand(Serial.read());   // rah-e test-e bi-gooshi (jalase 6)
  }
  char c = bleRead();
  if (c != 0) {
    handleCommand(c);
  }

  if (millis() - lastReport > 1000) {
    lastReport = millis();
    float angle = mpu.getAngleX();
    Serial.print("zaviye: ");
    Serial.println(angle);
    bleSend(String("zaviye: ") + String(angle) + "\n");
  }
  delay(10);
}
