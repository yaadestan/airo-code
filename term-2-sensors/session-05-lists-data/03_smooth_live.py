# Term 2 - Session 05 - narm kardane zende dadeh ba panjere-ye 5-tayi
from machine import Pin, ADC
import time

pot = ADC(Pin(34))
pot.atten(ADC.ATTN_11DB)

window = []  # panjere: faghat 5 gheraate akhar

while True:
    value = pot.read()
    window.append(value)   # jadid be akhare saf
    if len(window) > 5:
        window.pop(0)      # ghadimi-tarin az avale saf miravad
    total = 0
    for x in window:
        total = total + x
    smooth = total / len(window)
    print(f"Raw: {value}   Smooth: {smooth}")
    time.sleep_ms(200)
