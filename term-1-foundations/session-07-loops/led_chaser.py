# led_chaser.py — jalase 7
# cheragh dovande ba 3 LED
# ghermez: GPIO 25 / zard: GPIO 26 / sabz: GPIO 27
# har GPIO -> 220 ohm -> LED anode, cathode -> GND

import machine
import time

led_red = machine.Pin(25, machine.Pin.OUT)
led_yellow = machine.Pin(26, machine.Pin.OUT)
led_green = machine.Pin(27, machine.Pin.OUT)

delay = 0.15   # sorat-e davidan: in adad ra avaz kon

# ekhtiari: 3 cheshmak-e sari ba hame LED-ha, ghabl az shoroo
for i in range(3):
    led_red.value(1)
    led_yellow.value(1)
    led_green.value(1)
    time.sleep(delay)
    led_red.value(0)
    led_yellow.value(0)
    led_green.value(0)
    time.sleep(delay)

# davidan-e noor: ghermez -> zard -> sabz -> az aval
while True:
    led_red.value(1)       # ghermez roshan
    time.sleep(delay)
    led_red.value(0)       # ghermez khamoosh

    led_yellow.value(1)    # zard roshan
    time.sleep(delay)
    led_yellow.value(0)    # zard khamoosh

    led_green.value(1)     # sabz roshan
    time.sleep(delay)
    led_green.value(0)     # sabz khamoosh
