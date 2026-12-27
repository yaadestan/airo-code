# Jalase 10 - azhir ba do frekans
# mesle azhir e police: bam <-> zir
# Buzzer passive: paye + ba moghavemat 220 ohm be GPIO4 , paye - be GND

import machine
import time

buzzer = machine.PWM(machine.Pin(4))
buzzer.duty(512)   # seda roshan mimanad, faghat frekans avaz mishavad

while True:
    buzzer.freq(600)   # sedaye bam-tar
    time.sleep(0.4)
    buzzer.freq(900)   # sedaye zir-tar
    time.sleep(0.4)
