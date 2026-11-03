# two_buttons_logic.py — jalase 9
# do dokme, se LED: tasmim-haye tarkibi ba and va elif
# dokme 1: GPIO 32 <-> GND / dokme 2: GPIO 33 <-> GND (pull-up dakheli)
# LED-ha: ghermez GPIO 25 / zard GPIO 26 / sabz GPIO 27
# har GPIO -> 220 ohm -> LED anode, cathode -> GND
# yadet bashad: feshorde = 0, raha = 1

import machine
import time

button1 = machine.Pin(32, machine.Pin.IN, machine.Pin.PULL_UP)
button2 = machine.Pin(33, machine.Pin.IN, machine.Pin.PULL_UP)

led_red = machine.Pin(25, machine.Pin.OUT)
led_yellow = machine.Pin(26, machine.Pin.OUT)
led_green = machine.Pin(27, machine.Pin.OUT)

while True:
    b1 = button1.value()   # 0 yani feshorde
    b2 = button2.value()

    if b1 == 0 and b2 == 0:
        # har do feshorde -> faghat zard
        led_red.value(0)
        led_yellow.value(1)
        led_green.value(0)
    elif b1 == 0:
        # faghat dokme 1 -> faghat ghermez
        led_red.value(1)
        led_yellow.value(0)
        led_green.value(0)
    elif b2 == 0:
        # faghat dokme 2 -> faghat sabz
        led_red.value(0)
        led_yellow.value(0)
        led_green.value(1)
    else:
        # hich kodam -> hame khamoosh
        led_red.value(0)
        led_yellow.value(0)
        led_green.value(0)

    time.sleep(0.05)   # nafas-e kootah baraye board
