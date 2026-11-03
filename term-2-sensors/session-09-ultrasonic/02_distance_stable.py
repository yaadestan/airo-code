# Term 2 - Session 09 - miangin 5 khandan baraye adade paydar (yadavari S5)
from machine import Pin
import machine
import time

trig = Pin(5, Pin.OUT)
echo = Pin(18, Pin.IN)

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

def read_distance_avg():
    # 5 bar mikhanim, khandan-haye kharab (-1) ra kenar migozarim
    good = []
    for i in range(5):
        d = read_distance_cm()
        if d >= 0:
            good.append(d)
        time.sleep_ms(30)
    if len(good) == 0:
        return -1  # hame khandan-ha kharab budand
    total = 0
    for d in good:
        total = total + d
    return total // len(good)  # cm adade sahih ast, taghsime sahih kafi ast

while True:
    d = read_distance_avg()
    if d < 0:
        print("Hich khandane salemi nabud!")
    else:
        print(f"Fasele paydar: {d} cm")
    time.sleep_ms(300)
