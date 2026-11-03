# Term 2 - Session 08 - tabe set_angle: be jaye duty ba zavie harf mizanim
from machine import Pin, PWM
import time

servo = PWM(Pin(13), freq=50)

def set_angle(deg):
    # 0 ta 180 daraje -> duty 26 ta 123 (0.5ms ta 2.4ms az 20ms)
    duty = int(26 + (deg / 180) * 97)
    servo.duty(duty)

# demo: chand zavie mokhtalef ba mokth
set_angle(0)
time.sleep(1)
set_angle(45)
time.sleep(1)
set_angle(90)
time.sleep(1)
set_angle(135)
time.sleep(1)
set_angle(180)
time.sleep(1)

# dar payan servo ra vasat bogzar (baraye savar kardan parcham khub ast)
set_angle(90)
print("Demo zavie tamam shod - servo rooye 90 daraje")
