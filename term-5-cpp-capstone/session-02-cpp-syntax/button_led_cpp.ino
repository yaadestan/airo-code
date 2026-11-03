// Term 5 - Session 02 - tarjome-ye dokme+LED-e term 1 be C++
// LED + moghavemat 220 -> GPIO 25 / dokme beyne GPIO 32 va GND
const int LED_PIN = 25;
const int BUTTON_PIN = 32;

bool lastPressed = false;     // hafeze: halat-e ghabli-ye dokme

void setup() {
  pinMode(LED_PIN, OUTPUT);
  pinMode(BUTTON_PIN, INPUT_PULLUP);   // mesle Pin.PULL_UP-e term 1
  Serial.begin(115200);
}

void loop() {
  bool pressed = (digitalRead(BUTTON_PIN) == LOW);   // feshorde = LOW

  if (pressed) {
    digitalWrite(LED_PIN, HIGH);
  } else {
    digitalWrite(LED_PIN, LOW);
  }

  if (pressed != lastPressed) {       // faghat vaghti halat avaz shod
    Serial.println(pressed);          // 1 = feshorde shod, 0 = raha shod
    lastPressed = pressed;
  }
}
