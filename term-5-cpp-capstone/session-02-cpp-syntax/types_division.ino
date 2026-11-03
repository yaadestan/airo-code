// Term 5 - Session 02 - type-ha, Serial va azmayesh-e taghsim
int age = 13;            // adad-e sahih (mesle int-e Python)
float temp = 21.5;       // adad-e ashari (mesle float)
bool ledOn = true;       // faghat dorost/ghalat - harf-e kuchak!
String name = "AIRO";    // matn (mesle str) - S bozorg!

void setup() {
  Serial.begin(115200);            // shoroo-e goftogu ba sorat-e 115200
  Serial.println("salam az ESP32!");
  Serial.println(age);
  Serial.println(temp);
  Serial.println(name);

  // azmayesh-e taghsim: int/int kholase mishavad! (mesle // dar Python)
  Serial.println(1 / 2);      // 0
  Serial.println(7 / 2);      // 3
  Serial.println(1.0 / 2);    // 0.50 - kafi ast yek taraf ashari bashad
  Serial.println(7.0 / 2);    // 3.50
}

void loop() {
  // emrooz hame-ye azmayesh-ha yekbar dar setup ejra mishavand
}
