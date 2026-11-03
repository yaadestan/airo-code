# Term 3 - Session 05 - tormoz-e khodkar: halghe-ye sense-act
# HC-SR04: TRIG=5, ECHO=18 (ba maghsame voltage!) - robot.py az jalase 4
from machine import Pin
import machine
import robot
import time

trig = Pin(5, Pin.OUT)
echo = Pin(18, Pin.IN)

SPEED = 650      # sorat-e harekat
SAFE_CM = 25     # fasele-ye imen: nazdiktar az in -> tormoz!

def read_distance_cm():
    trig.value(0)
    time.sleep_us(2)
    trig.value(1)
    time.sleep_us(10)
    trig.value(0)
    t = machine.time_pulse_us(echo, 1, 30000)
    if t < 0:
        return -1  # timeout: chizi dar borde nist ya sim-keshi eshkal darad
    return t // 58

while True:
    d = read_distance_cm()
    if d >= 0 and d < SAFE_CM:
        robot.stop()
        print(f"TORMOZ! mane dar {d} cm")
    else:
        robot.forward(SPEED)
    time.sleep(0.05)   # 20 tasmim dar sanie
