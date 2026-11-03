# traffic_light_v1.py - jalase 11
# cheragh rahnamaei - version 1: charkhe-ye sade
# sabz -> zard -> ghermez -> dobare sabz
# ghermez: GPIO 25 / zard: GPIO 26 / sabz: GPIO 27
# har GPIO -> 220 ohm -> LED anode, cathode -> GND

import machine
import time

red = machine.Pin(25, machine.Pin.OUT)
yellow = machine.Pin(26, machine.Pin.OUT)
green = machine.Pin(27, machine.Pin.OUT)

while True:
    # ---------- FAZ 1: sabz ----------
    red.value(0)       # cheragh e faz e ghabl khamoosh
    yellow.value(0)
    green.value(1)
    time.sleep(6)

    # ---------- FAZ 2: zard ----------
    green.value(0)     # cheragh e faz e ghabl khamoosh
    yellow.value(1)
    time.sleep(2)

    # ---------- FAZ 3: ghermez ----------
    yellow.value(0)    # cheragh e faz e ghabl khamoosh
    red.value(1)
    time.sleep(6)
