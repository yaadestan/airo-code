# motor_check.py — jalase 3 term 3
# test-e jahat-e har motor, joda joda — robot rooye paye bashad!
# chap: ENA=32, IN1=26, IN2=27 | rast: ENB=33, IN3=14, IN4=25

import machine
import time

ena = machine.Pin(32, machine.Pin.OUT)
in1 = machine.Pin(26, machine.Pin.OUT)
in2 = machine.Pin(27, machine.Pin.OUT)

enb = machine.Pin(33, machine.Pin.OUT)
in3 = machine.Pin(14, machine.Pin.OUT)
in4 = machine.Pin(25, machine.Pin.OUT)

ena.value(1)       # har do darvazeh baz
enb.value(1)

print("motor CHAP bayad JELO becharkhad...")
in1.value(1)
in2.value(0)
time.sleep(2)
in1.value(0)
in2.value(0)
time.sleep(1)

print("motor RAST bayad JELO becharkhad...")
in3.value(1)
in4.value(0)
time.sleep(2)
in3.value(0)
in4.value(0)

ena.value(0)
enb.value(0)
print("tamam! agar motori AGHAB charkhid: do sim-e OUT hamaan motor ra jabeja kon.")
