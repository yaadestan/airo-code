# Term 1 - Session 08 - dokme + LED (baraye moghayese)
from machine import Pin

led = Pin(25, Pin.OUT)
button = Pin(32, Pin.IN, Pin.PULL_UP)

while True:
    if button.value() == 0:      # feshorde = 0 (pull-up)
        led.value(1)
    else:
        led.value(0)
