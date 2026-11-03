# Term 3 - Session 05 - tormoz-e do mantaghe-i: aheste dar nazdiki, tavaghof dar khatar
from machine import Pin
import machine
import robot
import time

trig = Pin(5, Pin.OUT)
echo = Pin(18, Pin.IN)

FAST = 700       # sorat dar rah-e baz
SLOW = 450       # sorat dar mantaghe-ye zard
STOP_CM = 25     # mantaghe-ye ghermez: tavaghof
SLOW_CM = 50     # mantaghe-ye zard: aheste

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
    good = []
    for i in range(3):
        d = read_distance_cm()
        if d >= 0:
            good.append(d)
        time.sleep_ms(10)
    if len(good) == 0:
        return -1
    total = 0
    for d in good:
        total = total + d
    return total // len(good)

while True:
    d = read_distance_stable()
    if d >= 0 and d < STOP_CM:
        robot.stop()
        print(f"TAVAGHOF: {d} cm")
    elif d >= 0 and d < SLOW_CM:
        robot.forward(SLOW)
        print(f"aheste... {d} cm")
    else:
        robot.forward(FAST)
    time.sleep(0.05)
