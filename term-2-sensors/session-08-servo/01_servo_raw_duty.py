# Term 2 - Session 08 - test dasti duty: servo ba adad khaam
from machine import Pin, PWM
import time

# freq=50 yani har 20ms yek frame farman -> zabane servo
servo = PWM(Pin(13), freq=50)

# duty 26 -> pulse hodud 0.5ms -> taghriban 0 daraje
servo.duty(26)
time.sleep(2)

# duty 74 -> vasat -> taghriban 90 daraje
servo.duty(74)
time.sleep(2)

# duty 123 -> pulse hodud 2.4ms -> taghriban 180 daraje
servo.duty(123)
time.sleep(2)

# bargasht be vasat va tamam
servo.duty(74)
print("Test duty tamam shod: 26 / 74 / 123")
