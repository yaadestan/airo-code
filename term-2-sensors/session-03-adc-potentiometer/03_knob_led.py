# Term 2 - Session 03 - volume-e noor: pot -> roshanayi LED
from machine import Pin, ADC, PWM
import time

pot = ADC(Pin(34))
pot.atten(ADC.ATTN_11DB)
led = PWM(Pin(25), freq=1000)

def map_value(x, in_min, in_max, out_min, out_max):
    # tabdil adad az yek baze be baze dige
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min

while True:
    raw = pot.read()                              # 0 ta 4095
    brightness = map_value(raw, 0, 4095, 0, 1023) # 0 ta 1023
    led.duty(brightness)
    print("raw:", raw, "-> duty:", brightness)
    time.sleep_ms(50)
