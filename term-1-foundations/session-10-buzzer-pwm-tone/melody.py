# Jalase 10 - melody ba jabe-ye note-ha
# ahang: Twinkle Twinkle Little Star
# adad 0 dakhel e jabe yani sokoot
# Buzzer passive: paye + ba moghavemat 220 ohm be GPIO4 , paye - be GND

import machine
import time

buzzer = machine.PWM(machine.Pin(4))

# jabe-ye note-ha (frekans bar hasbe Hz)
notes = [262, 262, 392, 392, 440, 440, 392, 0, 349, 349, 330, 330, 294, 294, 262]

for note in notes:
    if note == 0:
        buzzer.duty(0)     # sokoot e dakhel e ahang
        time.sleep(0.4)
    else:
        buzzer.freq(note)  # frekans e in note
        buzzer.duty(512)   # seda roshan
        time.sleep(0.4)    # tool e note
        buzzer.duty(0)     # sokoot e kootah beyne do note
        time.sleep(0.1)

buzzer.duty(0)   # payan e ahang: hatman sokoot
