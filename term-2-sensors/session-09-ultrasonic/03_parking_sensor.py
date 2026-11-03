# Term 2 - Session 09 - dastyar park: LED-haye mantaghe + beep ba sorate moteghayer
from machine import Pin, PWM
import machine
import time

trig = Pin(5, Pin.OUT)
echo = Pin(18, Pin.IN)

led_green = Pin(27, Pin.OUT)
led_yellow = Pin(26, Pin.OUT)
led_red = Pin(25, Pin.OUT)

buzzer = PWM(Pin(4), freq=880)
buzzer.duty(0)  # aval saket

def map_value(x, in_min, in_max, out_min, out_max):
    # tabdil adad az yek baze be baze dige
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min

def read_distance_cm():
    trig.value(0)
    time.sleep_us(2)
    trig.value(1)
    time.sleep_us(10)
    trig.value(0)
    t = machine.time_pulse_us(echo, 1, 30000)
    if t < 0:
        return -1  # timeout: chizi dar borde nist ya sim-keshi eshkal darad
    return t // 58

def beep(gap_ms):
    # yek beep kutah + sokut be andaze gap_ms
    buzzer.duty(512)
    time.sleep_ms(60)
    buzzer.duty(0)
    time.sleep_ms(gap_ms)

def show_zone(g, y, r):
    # har LED ra roshan/khamush kon: 1 roshan, 0 khamush
    led_green.value(g)
    led_yellow.value(y)
    led_red.value(r)

while True:
    d = read_distance_cm()
    if d < 0:
        # kharej az borde: hame chiz khamush va saket
        show_zone(0, 0, 0)
        buzzer.duty(0)
        time.sleep_ms(200)
    elif d > 60:
        # mantaghe amn: faghat sabz
        show_zone(1, 0, 0)
        buzzer.duty(0)
        time.sleep_ms(100)
    elif d > 25:
        # mantaghe ehtiat: zard + beep ba fasele (nazdiktar = tondtar)
        show_zone(0, 1, 0)
        gap = map_value(d, 25, 60, 100, 500)
        beep(gap)
    else:
        # mantaghe khatar: ghermez + beep kheyli tond
        show_zone(0, 0, 1)
        gap = map_value(d, 2, 25, 30, 100)
        beep(gap)
