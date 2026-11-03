# Term 2 - Session 03 - avalin khandan-e ADC az potentiometer
from machine import Pin, ADC
import time

pot = ADC(Pin(34))
pot.atten(ADC.ATTN_11DB)   # bedun-e in khat faghat ta hodud-e 1 volt dide mishavad

while True:
    value = pot.read()     # adadi beyn-e 0 ta 4095
    print("ADC:", value)
    time.sleep_ms(200)
