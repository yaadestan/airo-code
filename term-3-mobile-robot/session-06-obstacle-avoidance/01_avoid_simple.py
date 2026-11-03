# Term 3 - Session 06 - door zadan-e mane - noskhe-ye sade (hamishe be rast)
from machine import Pin
import machine
import robot
import time

trig = Pin(5, Pin.OUT)
echo = Pin(18, Pin.IN)

SPEED = 650
SAFE_CM = 25
TURN_90 = 0.45   # zaman-e charkhesh-e 90 daraje-ye robot-e khodet (jalase 4)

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

while True:
    d = read_distance_cm()
    if d >= 0 and d < SAFE_CM:
        # mane! aghab bekesh, becharkh, edame bede
        robot.stop()
        time.sleep(0.2)
        robot.backward_time(SPEED, 0.4)
        robot.turn_right_time(SPEED, TURN_90)
    else:
        robot.forward(SPEED)
    time.sleep(0.05)
