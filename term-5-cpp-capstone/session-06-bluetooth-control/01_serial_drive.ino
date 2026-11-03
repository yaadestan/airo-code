// Term 5 - Session 06 - maghz-e farman: test-e protocol az Serial Monitor
// protocol: F=jelo B=aghab L=chap R=rast S=ist
// hamin file masir-e Wokwi ham hast (BLE dar shabih-saz nist!)
// nokte: Serial Monitor ra rooye "No line ending" bogzar

// --- motor-ha: hamun pin-map-e sabet-e dore ---
const int ENA = 32;   // sorat-e motor-e chap (PWM)
const int IN1 = 26;
const int IN2 = 27;
const int IN3 = 14;
const int IN4 = 25;
const int ENB = 33;   // sorat-e motor-e rast (PWM)

const int SPEED = 550;       // sorat-e harekat-e mostaghim (0 ta 1023)
const int TURN_SPEED = 480;  // sorat-e charkhesh sar-e-ja

void setup() {
  Serial.begin(115200);
  setupMotors();
  Serial.println("amade! F/B/L/R/S + Enter");
}

void loop() {
  if (Serial.available() > 0) {
    char cmd = Serial.read();
    runCommand(cmd);
  }
  delay(20);
}

void runCommand(char cmd) {
  if (cmd == 'F') {
    forward();
  } else if (cmd == 'B') {
    back();
  } else if (cmd == 'L') {
    turnLeft();
  } else if (cmd == 'R') {
    turnRight();
  } else if (cmd == 'S') {
    stopMotors();
  } else {
    return;   // harf-e nashenakhte (mesl-e Enter-e namari): bikhial
  }
  Serial.print("OK ");
  Serial.println(cmd);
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
