# toggle_lamp.py — jalase 9
# kelid-e lamsi: yek bar feshar = roshan bemanad, feshar-e badi = khamoosh
# state variable + edge detection (last / now) + debounce sade
# dokme: GPIO 32 <-> GND (pull-up dakheli) / LED: GPIO 25 -> 220 ohm -> GND
# yadet bashad: feshorde = 0, raha = 1

import machine
import time

button = machine.Pin(32, machine.Pin.IN, machine.Pin.PULL_UP)
led = machine.Pin(25, machine.Pin.OUT)

lamp_state = 0   # hafeze-ye cheragh: 0 = khamoosh, 1 = roshan
last = 1         # khandan-e ghabli-ye dokme (aval raha ast)

while True:
    now = button.value()   # khandan-e alan

    if now == 0 and last == 1:
        # hamin alan feshorde shod! (lahze-ye feshar = edge)
        if lamp_state == 0:
            lamp_state = 1
        else:
            lamp_state = 0
        led.value(lamp_state)
        time.sleep(0.2)    # debounce sade: larzesh-e kontakt ra rad kon

    last = now             # in khat ra faramoosh nakon! (dars-e "meghdar-e kohne")
    time.sleep(0.02)
