# blink_3x.py
# se cheshmak ba khotot-e tekrari -- bedune halghe!
# (halghe ra jalase 7 yad migirim va in copy-paste bazneshaste mishavad)
# rooye bord ba esm-e main.py zakhire kon ta khodkar ejra shavad.

import machine
import time

# paye 25 ra khoruji kon va esmash ra bogzar led
led = machine.Pin(25, machine.Pin.OUT)

# --- cheshmak 1 ---
led.value(1)
time.sleep(1)
led.value(0)
time.sleep(1)

# --- cheshmak 2 ---
led.value(1)
time.sleep(1)
led.value(0)
time.sleep(1)

# --- cheshmak 3 ---
led.value(1)
time.sleep(1)
led.value(0)
time.sleep(1)
