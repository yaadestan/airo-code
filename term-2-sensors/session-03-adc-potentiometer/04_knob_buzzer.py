# Term 2 - Session 03 - piano-ye charkhan: pot -> farkans-e buzzer
from machine import Pin, ADC, PWM
import time

pot = ADC(Pin(34))
pot.atten(ADC.ATTN_11DB)
buzzer = PWM(Pin(4))
buzzer.duty(0)   # aval-e kar sakit!

def map_value(x, in_min, in_max, out_min, out_max):
    # tabdil adad az yek baze be baze dige
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min

buzzer.duty(512)   # seda roshan; az inja be bad faghat freq avaz mishavad

while True:
    raw = pot.read()
    tone = map_value(raw, 0, 4095, 200, 2000)   # 200 ta 2000 Hz
    buzzer.freq(tone)
    print("raw:", raw, "-> freq:", tone)
    time.sleep_ms(50)
