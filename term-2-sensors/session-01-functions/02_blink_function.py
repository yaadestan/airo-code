# Term 2 - Session 01 - blink ba parameter (LED 25)
from machine import Pin
import time

led_red = Pin(25, Pin.OUT)

def blink(pin_obj, times, delay_ms):
    # pin_obj: kodam LED, times: chand bar, delay_ms: sorat-e cheshmak
    for i in range(times):
        pin_obj.value(1)
        time.sleep_ms(delay_ms)
        pin_obj.value(0)
        time.sleep_ms(delay_ms)

blink(led_red, 3, 500)    # 3 bar cheshmak-e aram
time.sleep_ms(1000)
blink(led_red, 10, 100)   # 10 bar cheshmak-e tond
