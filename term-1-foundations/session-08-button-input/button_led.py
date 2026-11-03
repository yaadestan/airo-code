# button_led.py — jalase 8
# cheragh feshari: ta dokme feshorde ast, LED roshan mimanad
# dokme: yek paye be GPIO 32, paye-ye antaraf be GND (pull-up dakheli)
# LED ghermez: GPIO 25 -> 220 ohm -> LED anode, cathode -> GND
# yadet bashad: dokme feshorde = 0, raha = 1 (manteq-e varooneh!)

import machine
import time

button = machine.Pin(32, machine.Pin.IN, machine.Pin.PULL_UP)
led = machine.Pin(25, machine.Pin.OUT)

while True:
    if button.value() == 0:
        # dokme feshorde ast -> LED roshan
        led.value(1)
    else:
        # dokme raha ast -> LED khamoosh
        led.value(0)
    time.sleep(0.05)   # kami sabr, ta loop aroom bacharkhad
