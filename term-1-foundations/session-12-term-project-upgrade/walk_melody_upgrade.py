# walk_melody_upgrade.py - jalase 12
# upgrade: melody e aber be jaye boogh e sade
# hamoon traffic_light_v2 e jalase 11 - faghat faz e aber avaz shode
# melody: do note ye tekrari, mesle cheragh e aber e vaghei dar kheili keshvar-ha
# ghermez: GPIO 25 / zard: GPIO 26 / sabz: GPIO 27
# dokme-ye aber: GPIO32 / buzzer: GPIO4 (ba moghavemat 220 ohm)

import machine
import time

red = machine.Pin(25, machine.Pin.OUT)
yellow = machine.Pin(26, machine.Pin.OUT)
green = machine.Pin(27, machine.Pin.OUT)
button = machine.Pin(32, machine.Pin.IN, machine.Pin.PULL_UP)
buzzer = machine.PWM(machine.Pin(4))
buzzer.duty(0)   # avval e kar: sokoot

request = 0

# jabe-ye note-haye melody e aber (jalase 10) - 0 yani sokoot
walk_notes = [523, 392, 0, 523, 392, 0, 523, 392, 0, 523, 392]

while True:
    # ---------- FAZ 1: sabz (60 chort e 0.1 sanie) ----------
    red.value(0)
    yellow.value(0)
    green.value(1)
    for i in range(60):
        if button.value() == 0:
            request = 1
        time.sleep(0.1)

    # ---------- FAZ 2: zard (20 chort) ----------
    green.value(0)
    yellow.value(1)
    for i in range(20):
        if button.value() == 0:
            request = 1
        time.sleep(0.1)

    # ---------- FAZ 3: ghermez ----------
    yellow.value(0)
    red.value(1)
    if request == 1:
        # melody e oboor e aber be jaye boogh e sade
        for note in walk_notes:
            if note == 0:
                buzzer.duty(0)      # sokoot e dakhel e melody
                time.sleep(0.35)
            else:
                buzzer.freq(note)
                buzzer.duty(512)
                time.sleep(0.35)
                buzzer.duty(0)      # sokoot e kootah beyne do note
                time.sleep(0.1)
        buzzer.duty(0)      # hatman sokoot ghabl az kharooj az faz
        time.sleep(2)       # kami ghermez e ezafe baraye aber
        request = 0
    else:
        # ghermez e adi (60 chort)
        for i in range(60):
            if button.value() == 0:
                request = 1
            time.sleep(0.1)
