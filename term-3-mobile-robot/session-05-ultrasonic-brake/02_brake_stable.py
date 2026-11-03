# Term 3 - Session 05 - tormoz-e paydar: miangin-giri baraye hazf-e noise (Term 2 - S5)
from machine import Pin
import machine
import robot
import time

trig = Pin(5, Pin.OUT)
echo = Pin(18, Pin.IN)

SPEED = 650
SAFE_CM = 25

def read_distance_cm():
    trig.value(0)
    time.sleep_us(2)
    trig.value(1)
    time.sleep_us(10)
    trig.value(0)
    t = machine.time_pulse_us(echo, 1, 30000)
    if t < 0:
        return -1
    return t // 58

def read_distance_stable():
    # 3 bar mikhanim, khandan-haye kharab (-1) ra kenar migozarim
    good = []
    for i in range(3):
        d = read_distance_cm()
        if d >= 0:
            good.append(d)
        time.sleep_ms(10)
    if len(good) == 0:
        return -1  # hame khandan-ha kharab budand
    total = 0
    for d in good:
        total = total + d
    return total // len(good)

while True:
    d = read_distance_stable()
    if d >= 0 and d < SAFE_CM:
        robot.stop()
        print(f"TORMOZ! mane dar {d} cm")
    else:
        robot.forward(SPEED)
    time.sleep(0.05)
