// Term 5 - Session 05 - filter-e miangin ba araye (hamun ide-ye term 2!)
// khorooji baraye Serial Plotter: do adad kenar-e ham -> do khat-e zende
#include <Wire.h>
#include <MPU6050_light.h>

MPU6050 mpu(Wire);

const int N = 10;        // panjare-ye filter: 10 khandan-e akhir
float readings[N];       // araye: 10 khane-ye float kenar-e ham
int idx = 0;             // jaygah-e badi ke bayad por shavad

void setup() {
  Serial.begin(115200);
  Wire.begin();
  int status = mpu.begin();
  while (status != 0) {
  }
  delay(1000);
  mpu.calcOffsets();
}

void loop() {
  mpu.update();
  float raw = mpu.getAccAngleX();   // zavie faghat az shetab-sanj: asabi va por-larzesh

  readings[idx] = raw;              // jadidtarin jaye ghadimitarin minshinad
  idx = idx + 1;
  if (idx >= N) {
    idx = 0;                        // tah-e araye -> bargard khane-ye aval
  }

  float sum = 0;
  for (int i = 0; i < N; i++) {
    sum = sum + readings[i];
  }
  float smooth = sum / N;           // miangin-e 10 ta-ye akhir

  Serial.print(raw);                // khat-e aval-e plotter: kham
  Serial.print(" ");
  Serial.println(smooth);           // khat-e dovvom: filter-shode
  delay(50);
}
