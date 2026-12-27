# traffic_light_night_mode.py - jalase 12
# upgrade: halat e shab
# dokme 2 (GPIO33): jabejaei beyn e halat e adi va zard e cheshmak-zan
# edge detection ba last/now (jalase 9) dakhel e chort-haye polling (jalase 11)
# ghermez: GPIO 25 / zard: GPIO 26 / sabz: GPIO 27
# dokme-ye aber: GPIO32 / dokme-ye halat: GPIO33 / buzzer: GPIO4 (ba moghavemat 220 ohm)

import machine
import time

red = machine.Pin(25, machine.Pin.OUT)
yellow = machine.Pin(26, machine.Pin.OUT)
green = machine.Pin(27, machine.Pin.OUT)
walk_button = machine.Pin(32, machine.Pin.IN, machine.Pin.PULL_UP)
mode_button = machine.Pin(33, machine.Pin.IN, machine.Pin.PULL_UP)
buzzer = machine.PWM(machine.Pin(4))
buzzer.duty(0)   # avval e kar: sokoot

request = 0      # darkhast e aber (jalase 11)
mode = 0         # 0 = halat e adi , 1 = halat e shab
last_mode = 1    # akharin vaziat e dokme 2 (1 yani raha)

while True:
    if mode == 0:
        # ---------- FAZ 1: sabz (60 chort e 0.1 sanie) ----------
        red.value(0)
        yellow.value(0)
        green.value(1)
        for i in range(60):
            if walk_button.value() == 0:
                request = 1
            now_mode = mode_button.value()
            if now_mode == 0 and last_mode == 1:   # lahze-ye feshar
                if mode == 0:
                    mode = 1
                else:
                    mode = 0
            last_mode = now_mode                   # kohne ra taze kon!
            time.sleep(0.1)

    if mode == 0:
        # ---------- FAZ 2: zard (20 chort) ----------
        green.value(0)
        yellow.value(1)
        for i in range(20):
            if walk_button.value() == 0:
                request = 1
            now_mode = mode_button.value()
            if now_mode == 0 and last_mode == 1:
                if mode == 0:
                    mode = 1
                else:
                    mode = 0
            last_mode = now_mode
            time.sleep(0.1)

    if mode == 0:
        # ---------- FAZ 3: ghermez ----------
        yellow.value(0)
        red.value(1)
        if request == 1:
            # ghermez e boland-tar + 8 boogh e aber (jalase 11)
            for i in range(8):
                buzzer.freq(880)
                buzzer.duty(512)
                time.sleep(0.3)
                buzzer.duty(0)
                time.sleep(0.7)
            request = 0
        else:
            # ghermez e adi (60 chort)
            for i in range(60):
                if walk_button.value() == 0:
                    request = 1
                now_mode = mode_button.value()
                if now_mode == 0 and last_mode == 1:
                    if mode == 0:
                        mode = 1
                    else:
                        mode = 0
                last_mode = now_mode
                time.sleep(0.1)

    if mode == 1:
        # ---------- HALAT E SHAB: faghat zard e cheshmak-zan ----------
        red.value(0)
        green.value(0)
        buzzer.duty(0)     # agar booghi mande bood, ghat shavad
        yellow.value(1)    # nim sanie roshan (5 chort)
        for i in range(5):
            now_mode = mode_button.value()
            if now_mode == 0 and last_mode == 1:
                if mode == 0:
                    mode = 1
                else:
                    mode = 0
            last_mode = now_mode
            time.sleep(0.1)
        yellow.value(0)    # nim sanie khamoosh (5 chort)
        for i in range(5):
            now_mode = mode_button.value()
            if now_mode == 0 and last_mode == 1:
                if mode == 0:
                    mode = 1
                else:
                    mode = 0
            last_mode = now_mode
            time.sleep(0.1)
