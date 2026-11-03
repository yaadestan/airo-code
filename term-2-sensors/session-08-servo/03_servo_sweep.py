# Term 2 - Session 08 - sweep narm: jaroo kardan zavie mesle radar
from machine import Pin, PWM
import time

servo = PWM(Pin(13), freq=50)

def set_angle(deg):
    # 0 ta 180 daraje -> duty 26 ta 123 (0.5ms ta 2.4ms az 20ms)
    duty = int(26 + (deg / 180) * 97)
    servo.duty(duty)

# 5 ta 175: az mahdude mechanici dur mimanim ta servo zire feshar nabashad
while True:
    # raft: ghadam-haye 2 daraje-i, har ghadam 15ms
    for deg in range(5, 176, 2):
        set_angle(deg)
        time.sleep_ms(15)
    # bargasht: haman rah ra bar-aks
    for deg in range(175, 4, -2):
        set_angle(deg)
        time.sleep_ms(15)
