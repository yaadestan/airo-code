# Term 2 - Session 02 - fade up: roshan shodan-e narm ba halghe-ye for
from machine import Pin, PWM
import time

led = PWM(Pin(25), freq=1000)

for d in range(0, 1024, 20):
    led.duty(d)          # har dor yek pele roshantar
    time.sleep_ms(30)

led.duty(1023)   # akhar-e kar: kamelan roshan
print("Fade tamam shod!")
