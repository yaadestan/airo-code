# Jalase 10 - avalin boogh ba Buzzer
# Buzzer passive: paye + ba moghavemat 220 ohm be GPIO4 , paye - be GND

import machine
import time

buzzer = machine.PWM(machine.Pin(4))

buzzer.freq(440)   # 440 larzesh dar sanie (nota A4)
buzzer.duty(512)   # seda roshan: nesfe vaght roshan, nesfe vaght khamoosh
time.sleep(1)      # 1 sanie boogh
buzzer.duty(0)     # sokoot
