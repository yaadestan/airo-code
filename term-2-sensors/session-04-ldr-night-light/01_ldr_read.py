# Term 2 - Session 04 - khandan sensor nour (LDR) baraye calibration
from machine import Pin, ADC
import time

# LDR beyn 3V3 va pin 35, moghavemat 10k beyn pin 35 va GND
ldr = ADC(Pin(35))
ldr.atten(ADC.ATTN_11DB)  # bedune in, faghat ta hodud 1 volt andaze migirad

while True:
    value = ldr.read()  # adad beyn 0 ta 4095
    print("Light:", value)
    time.sleep_ms(200)
