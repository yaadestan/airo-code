# Term 2 - Session 02 - crossfade: alaklang-e noor beyn-e do LED
from machine import Pin, PWM
import time

led_red = PWM(Pin(25), freq=1000)
led_green = PWM(Pin(27), freq=1000)

def crossfade_to_green():
    # sabz bala miravad, ghermez payin miayad
    for d in range(0, 1024, 10):
        led_green.duty(d)
        led_red.duty(1023 - d)
        time.sleep_ms(10)

def crossfade_to_red():
    # ghermez bala miravad, sabz payin miayad
    for d in range(0, 1024, 10):
        led_red.duty(d)
        led_green.duty(1023 - d)
        time.sleep_ms(10)

led_red.duty(1023)    # shoroo: ghermez roshan
led_green.duty(0)     # sabz khamush

while True:
    crossfade_to_green()
    time.sleep_ms(300)
    crossfade_to_red()
    time.sleep_ms(300)
