# Term 4 - Session 04 - test-e sensor-ha ghabl az web: DHT11 + LDR
from machine import Pin, ADC
import dht
import time

sensor = dht.DHT11(Pin(16))
ldr = ADC(Pin(35))
ldr.atten(ADC.ATTN_11DB)   # bedune in, faghat ta hodud 1 volt andaze migirad

while True:
    try:
        sensor.measure()
        t = sensor.temperature()
        h = sensor.humidity()
        light = ldr.read()                # 0 ta 4095
        light_pct = light * 100 // 4095   # tabdil be darsad (0 ta 100)
        print(f"Temp: {t} C | Hum: {h} % | Light: {light_pct} %")
    except OSError:
        print("khata dar khandan-e DHT11!")
    time.sleep(2)
