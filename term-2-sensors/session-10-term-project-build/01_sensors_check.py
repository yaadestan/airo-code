# Term 2 - Session 10 - Stage A: check kardan DHT11 va LDR ba ham
# Istgah havashenasi roomizi - ghadam e aval

from machine import Pin, ADC
import dht
import time

# ---------- sakht-afzar ----------
sensor = dht.DHT11(Pin(16))
ldr = ADC(Pin(35))
ldr.atten(ADC.ATTN_11DB)  # bedune in, faghat ta hodud e 1 volt mikhanad (dars 3)

# ---------- halghe asli ----------
while True:
    light = ldr.read()  # LDR khataye zamani nadarad, birun e try
    try:
        sensor.measure()
        t = sensor.temperature()
        h = sensor.humidity()
        print(f"Temp: {t} C | Hum: {h} % | Light: {light}")
    except OSError:
        print("Khata dar khandan sensor! sim-keshi ra check kon")
    time.sleep(2)  # DHT11 kondtar az 2 sanie javab nemidahad (dars 6)
