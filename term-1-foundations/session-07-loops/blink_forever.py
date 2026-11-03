# blink_forever.py — jalase 7
# cheshmak bi-payan ba while True
# LED ghermez: GPIO 25 -> 220 ohm -> LED anode, cathode -> GND

import machine
import time

led = machine.Pin(25, machine.Pin.OUT)

while True:
    led.value(1)       # roshan kardan LED
    time.sleep(0.5)    # nim sanie sabr kon
    led.value(0)       # khamoosh kardan LED
    time.sleep(0.5)    # nim sanie sabr kon
