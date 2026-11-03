# motor_direction.py — jalase 2 term 3
# jahat-e motor ba IN1/IN2 (L298N) — ENA felan digital (full)
# ENA=32, IN1=26, IN2=27 — GND moshtarak yadet nare!

import machine
import time

ena = machine.Pin(32, machine.Pin.OUT)
in1 = machine.Pin(26, machine.Pin.OUT)
in2 = machine.Pin(27, machine.Pin.OUT)

ena.value(1)       # darvazeh-ye ghodrat: kamel baz

print("jelo...")
in1.value(1)       # IN1=1, IN2=0 -> jelo
in2.value(0)
time.sleep(2)

print("stop")
in1.value(0)       # IN1=0, IN2=0 -> stop
in2.value(0)
time.sleep(1)

print("aghab...")
in1.value(0)       # IN1=0, IN2=1 -> aghab
in2.value(1)
time.sleep(2)

print("stop")
in1.value(0)
in2.value(0)
ena.value(0)       # darvazeh baste
print("tamam!")
