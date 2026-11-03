# robot.py — jalase 3 term 3
# module-ye harekat-e robot-e 2 charkh — IN FILE RA ROOYE KHODE ESP32 ZAKHIRE KON!
# motor chap (A): ENA=32, IN1=26, IN2=27
# motor rast (B): ENB=33, IN3=14, IN4=25
# speed: 0 ta 1023 (haman duty-e PWM)

import machine

ena = machine.PWM(machine.Pin(32))
ena.freq(1000)
in1 = machine.Pin(26, machine.Pin.OUT)
in2 = machine.Pin(27, machine.Pin.OUT)

enb = machine.PWM(machine.Pin(33))
enb.freq(1000)
in3 = machine.Pin(14, machine.Pin.OUT)
in4 = machine.Pin(25, machine.Pin.OUT)

def stop():
    ena.duty(0)        # ghodrat-e har do motor: sefr
    enb.duty(0)
    in1.value(0)
    in2.value(0)
    in3.value(0)
    in4.value(0)

def forward(speed):
    in1.value(1)       # chap: jelo
    in2.value(0)
    in3.value(1)       # rast: jelo
    in4.value(0)
    ena.duty(speed)
    enb.duty(speed)

def backward(speed):
    in1.value(0)       # chap: aghab
    in2.value(1)
    in3.value(0)       # rast: aghab
    in4.value(1)
    ena.duty(speed)
    enb.duty(speed)

def turn_right(speed):
    in1.value(1)       # chap: jelo
    in2.value(0)
    in3.value(0)       # rast: aghab
    in4.value(1)
    ena.duty(speed)
    enb.duty(speed)

def turn_left(speed):
    in1.value(0)       # chap: aghab
    in2.value(1)
    in3.value(1)       # rast: jelo
    in4.value(0)
    ena.duty(speed)
    enb.duty(speed)

stop()                 # dar shoroo hame chiz khamoosh — imeni!
