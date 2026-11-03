# Term 2 - Session 05 - jam kardan 10 gheraat az potentiometer va miangin
from machine import Pin, ADC
import time

pot = ADC(Pin(34))
pot.atten(ADC.ATTN_11DB)

readings = []  # liste khali

# 10 bar bekhan va be list ezafe kon
for i in range(10):
    readings.append(pot.read())
    time.sleep_ms(50)

print("Gheraat-ha:", readings)

# jame hame adad-ha ba halghe
total = 0
for x in readings:
    total = total + x

avg = total / len(readings)
print(f"Miangin: {avg}")

# yadet bashad: akharin index = len - 1
print("Ozve aval:", readings[0])
print("Ozve akhar:", readings[9])
