// Term 5 - Session 01 - Blink dar C++ (tarjome-ye blink-e term 1)
// LED + moghavemat 220 -> GPIO 25 (pin-map-e standard-e dore)

void setup() {
  pinMode(25, OUTPUT);        // pin 25 ra khorooji kon (mesle Pin(25, Pin.OUT))
}

void loop() {
  digitalWrite(25, HIGH);     // LED roshan (mesle led.value(1))
  delay(500);                 // 500 millisanie sabr kon (mesle time.sleep(0.5))
  digitalWrite(25, LOW);      // LED khamush
  delay(500);
}
