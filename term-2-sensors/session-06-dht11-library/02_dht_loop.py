# Term 2 - Session 06 - khandane dama va rotubat har 2 sanie
from machine import Pin
import dht
import time

sensor = dht.DHT11(Pin(16))

while True:
    sensor.measure()
    t = sensor.temperature()
    h = sensor.humidity()
    print(f"Temp: {t} C   Hum: {h} %")
    time.sleep(2)  # DHT11 kond ast: tondtar az har 2 sanie napors!
