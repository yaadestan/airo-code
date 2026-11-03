# motor_speed.py — jalase 2 term 3
# sorat-e motor ba PWM rooye ENA
# ENA=32 (PWM 1000Hz), IN1=26, IN2=27

import machine
import time

ena = machine.PWM(machine.Pin(32))
ena.freq(1000)     # frekans-e PWM
ena.duty(0)        # aval sefr — motor khamoosh

in1 = machine.Pin(26, machine.Pin.OUT)
in2 = machine.Pin(27, machine.Pin.OUT)

in1.value(1)       # jahat: jelo
in2.value(0)

speeds = [500, 700, 900, 1023]   # nardeban-e sorat

for s in speeds:
    print(f"duty = {s}")
    ena.duty(s)
    time.sleep(2)

print("stop")
ena.duty(0)
in1.value(0)
in2.value(0)
print("tamam!")
