# count_blink.py — jalase 7
# cheshmak daghighan 5 bar ba for va range + shomarande
# LED ghermez: GPIO 25 -> 220 ohm -> LED anode, cathode -> GND

import machine
import time

led = machine.Pin(25, machine.Pin.OUT)

for i in range(5):
    print(f"cheshmak {i}")   # shomarande az 0 shoroo mishavad
    led.value(1)             # roshan
    time.sleep(0.3)
    led.value(0)             # khamoosh
    time.sleep(0.3)

print("tamam shod!")
