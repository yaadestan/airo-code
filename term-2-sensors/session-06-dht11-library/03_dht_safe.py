# Term 2 - Session 06 - khandane amn ba try/except (kamarbande imeni)
from machine import Pin
import dht
import time

sensor = dht.DHT11(Pin(16))

while True:
    try:
        sensor.measure()
        t = sensor.temperature()
        h = sensor.humidity()
        print("Temp:", t, "Hum:", h)
    except OSError:
        print("Khata dar khandan sensor! sim-keshi ra check kon")
    time.sleep(2)
