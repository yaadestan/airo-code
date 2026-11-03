# Term 2 - Session 09 - avalin andaze-giri fasele ba HC-SR04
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

while True:
    d = read_distance_cm()
    if d < 0:
        print("Kharej az borde ya khataye sim-keshi!")
    else:
        print(f"Fasele: {d} cm")
    time.sleep_ms(200)
