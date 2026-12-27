// Term 5 - Session 06 - robot-e BLE: control ba gushi
// protocol: F=jelo B=aghab L=chap R=rast S=ist (harf-e kuchak ham OK)
// noskhe-ye NAHAYI bad az code review-e AI:
//   + harf-haye kuchak paziroft-e shodand (pishnahad-e dorost)
//   - "init dakhel-e loop" rad shod - ba azmayesh hich sodi nadasht! (pishnahad-e ghalat)
// block-e BLE yek "ghete-ye amade" ast: naghsh-e har khat ra befahm, hefz lazem nist

#include <BLEDevice.h>
#include <BLEServer.h>
#include <BLE2902.h>

// --- UUID: shomare-shenasname-ye standard-e "Nordic UART" ---
// terminal-app-haye BLE hamin ra mishenasand
#define SERVICE_UUID "6E400001-B5A3-F393-E0A9-E50E24DCCA9E"
#define RX_UUID      "6E400002-B5A3-F393-E0A9-E50E24DCCA9E"
#define TX_UUID      "6E400003-B5A3-F393-E0A9-E50E24DCCA9E"

BLECharacteristic *rxChar;   // keshoo-yi ke gushi farman-ha ra dar an mindazad
BLECharacteristic *txChar;   // keshoo-yi ke ma javab-ha ra dar an migozarim

// --- motor-ha: hamun pin-map-e sabet-e dore ---
const int ENA = 32;   // sorat-e motor-e chap (PWM)
const int IN1 = 26;
const int IN2 = 27;
const int IN3 = 14;
const int IN4 = 25;
const int ENB = 33;   // sorat-e motor-e rast (PWM)

const int SPEED = 550;       // sorat-e harekat-e mostaghim (0 ta 1023)
const int TURN_SPEED = 480;  // sorat-e charkhesh sar-e-ja

// --- vaghti ertebat-e gooshi ghat shavad (in ham "ghete-ye amade" ast) ---
void stopMotors();   // moarefi-ye zoodhengam: matn-e tabe payin-e file ast

class AiroEvents : public BLEServerCallbacks {
  public:
  void onDisconnect(BLEServer *server) {
    stopMotors();                 // ertebat raft -> motor-ha ist!
    server->startAdvertising();   // dobare jar bezan: "man injam!"
  }
};

void setup() {
  Serial.begin(115200);
  setupMotors();

  // --- block-e amade-ye BLE: dokke va keshoo-ha ---
  BLEDevice::init("AIRO-ROBOT");                 // esm-i ke gushi mibinad
  BLEServer *server = BLEDevice::createServer();
  server->setCallbacks(new AiroEvents());
  BLEService *service = server->createService(SERVICE_UUID);
  rxChar = service->createCharacteristic(RX_UUID,
      BLECharacteristic::PROPERTY_WRITE | BLECharacteristic::PROPERTY_WRITE_NR);
  txChar = service->createCharacteristic(TX_UUID, BLECharacteristic::PROPERTY_NOTIFY);
  txChar->addDescriptor(new BLE2902());
  service->start();                              // dokke baz!
  server->getAdvertising()->start();             // jar zadan: "man injam!"

  Serial.println("BLE roshan shod. esm: AIRO-ROBOT");
}

void loop() {
  // rah-e 1: farman az cable USB (baraye test rooye miz)
  if (Serial.available() > 0) {
    char cmd = Serial.read();
    runCommand(cmd);
  }

  // rah-e 2: farman az gushi (keshoo-ye RX ra sar bezan)
  String v = rxChar->getValue();
  if (v.length() > 0) {
    char cmd = v.charAt(0);
    rxChar->setValue("");        // keshoo ra khali kon baraye farman-e badi
    runCommand(cmd);
  }

  delay(20);
}

void runCommand(char cmd) {
  // pishnahad-e dorost-e code review: harf-e kuchak ra ham bepazir
  if (cmd == 'F' || cmd == 'f') {
    forward();
  } else if (cmd == 'B' || cmd == 'b') {
    back();
  } else if (cmd == 'L' || cmd == 'l') {
    turnLeft();
  } else if (cmd == 'R' || cmd == 'r') {
    turnRight();
  } else if (cmd == 'S' || cmd == 's') {
    stopMotors();
  } else {
    return;   // harf-e nashenakhte (mesl-e Enter-e namari): bikhial
  }
  Serial.print("OK ");
  Serial.println(cmd);
  reply(cmd);
}

void reply(char cmd) {
  // javab be gushi: dar keshoo-ye TX bogzar va khabar bede
  String msg = "OK ";
  msg = msg + cmd;
  txChar->setValue(msg);
  txChar->notify();
}

void setupMotors() {
  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);
  pinMode(IN3, OUTPUT);
  pinMode(IN4, OUTPUT);
  ledcAttach(ENA, 1000, 10);   // 10 bit -> 0 ta 1023
  ledcAttach(ENB, 1000, 10);
  stopMotors();
}

void forward() {
  digitalWrite(IN1, HIGH);
  digitalWrite(IN2, LOW);
  digitalWrite(IN3, HIGH);
  digitalWrite(IN4, LOW);
  ledcWrite(ENA, SPEED);
  ledcWrite(ENB, SPEED);
}

void back() {
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, HIGH);
  digitalWrite(IN3, LOW);
  digitalWrite(IN4, HIGH);
  ledcWrite(ENA, SPEED);
  ledcWrite(ENB, SPEED);
}

void turnLeft() {
  digitalWrite(IN1, LOW);    // chap aghab
  digitalWrite(IN2, HIGH);
  digitalWrite(IN3, HIGH);   // rast jelo
  digitalWrite(IN4, LOW);
  ledcWrite(ENA, TURN_SPEED);
  ledcWrite(ENB, TURN_SPEED);
}

void turnRight() {
  digitalWrite(IN1, HIGH);   // chap jelo
  digitalWrite(IN2, LOW);
  digitalWrite(IN3, LOW);    // rast aghab
  digitalWrite(IN4, HIGH);
  ledcWrite(ENA, TURN_SPEED);
  ledcWrite(ENB, TURN_SPEED);
}

void stopMotors() {
  ledcWrite(ENA, 0);
  ledcWrite(ENB, 0);
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, LOW);
  digitalWrite(IN3, LOW);
  digitalWrite(IN4, LOW);
}
