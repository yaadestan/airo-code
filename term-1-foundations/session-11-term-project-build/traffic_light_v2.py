# traffic_light_v2.py - jalase 11
# cheragh rahnamaei - version 2 (kamel)
# + dokme-ye aber (GPIO32) + boogh e aber (GPIO4)
# be jaye yek khab e boland: chort-haye kootah + check e dokme (polling)
# ghermez: GPIO 25 / zard: GPIO 26 / sabz: GPIO 27
# dokme: yek paye be GPIO32, paye-ye ghotri be GND (pull-up dakheli)
# buzzer passive: + ba moghavemat 220 ohm be GPIO4 , - be GND

import machine
import time

red = machine.Pin(25, machine.Pin.OUT)
yellow = machine.Pin(26, machine.Pin.OUT)
green = machine.Pin(27, machine.Pin.OUT)
button = machine.Pin(32, machine.Pin.IN, machine.Pin.PULL_UP)
buzzer = machine.PWM(machine.Pin(4))
buzzer.duty(0)   # avval e kar: sokoot

request = 0      # 0 yani hich aber montazer nist

while True:
    # ---------- FAZ 1: sabz (6 sanie = 60 chort e 0.1 sanie) ----------
    red.value(0)       # cheragh e faz e ghabl khamoosh
    yellow.value(0)
    green.value(1)
    for i in range(60):
        if button.value() == 0:    # 0 yani dokme feshorde shode
            request = 1            # darkhast e aber sabt shod
        time.sleep(0.1)

    # ---------- FAZ 2: zard (2 sanie = 20 chort) ----------
    green.value(0)     # cheragh e faz e ghabl khamoosh
    yellow.value(1)
    for i in range(20):
        if button.value() == 0:
            request = 1
        time.sleep(0.1)

    # ---------- FAZ 3: ghermez ----------
    yellow.value(0)    # cheragh e faz e ghabl khamoosh
    red.value(1)
    if request == 1:
        # ghermez e boland-tar + 8 boogh baraye oboor e aber
        for i in range(8):
            buzzer.freq(880)
            buzzer.duty(512)   # boogh
            time.sleep(0.3)
            buzzer.duty(0)     # sokoot
            time.sleep(0.7)
        request = 0            # darkhast anjam shod
    else:
        # ghermez e adi (6 sanie) - dokme ra baz ham check mikonim
        for i in range(60):
            if button.value() == 0:
                request = 1
            time.sleep(0.1)
