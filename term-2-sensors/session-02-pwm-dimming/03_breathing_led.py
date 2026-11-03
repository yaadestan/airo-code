# Term 2 - Session 02 - LED-e nafas-kesh: fade_in + fade_out
from machine import Pin, PWM
import time

led = PWM(Pin(25), freq=1000)

def fade_in():
    # az khamush ta por-noor, pele pele
    for d in range(0, 1024, 20):
        led.duty(d)
        time.sleep_ms(15)
    led.duty(1023)

def fade_out():
    # az por-noor ta khamush; ghadam-e manfi!
    for d in range(1023, -1, -20):
        led.duty(d)
        time.sleep_ms(15)
    led.duty(0)   # motmaen shavim kamelan khamush ast

while True:
    fade_in()
    fade_out()
    time.sleep_ms(200)   # yek maks-e kutah beyn-e nafas-ha
