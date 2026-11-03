# Term 2 - Session 01 - remote yek-dokmei: har feshar yek show
from machine import Pin, PWM
import time

led_red = Pin(25, Pin.OUT)
led_yellow = Pin(26, Pin.OUT)
led_green = Pin(27, Pin.OUT)
button1 = Pin(32, Pin.IN, Pin.PULL_UP)
buzzer = PWM(Pin(4))
buzzer.duty(0)   # aval-e kar seda ra ghat kon!

def blink(pin_obj, times, delay_ms):
    # cheshmak: kodam LED, chand bar, ba che sorati
    for i in range(times):
        pin_obj.value(1)
        time.sleep_ms(delay_ms)
        pin_obj.value(0)
        time.sleep_ms(delay_ms)

def beep(freq_hz, duration_ms):
    # yek boogh-e kutah ba farkans-e delkhah
    buzzer.freq(freq_hz)
    buzzer.duty(512)    # seda roshan
    time.sleep_ms(duration_ms)
    buzzer.duty(0)      # seda khamush

def chase(delay_ms):
    # mowj-e noor: ghermez -> zard -> sabz
    blink(led_red, 1, delay_ms)
    blink(led_yellow, 1, delay_ms)
    blink(led_green, 1, delay_ms)

def show():
    # kargardan-e nomayesh: hame chiz ra be saf mikonad
    chase(150)
    chase(150)
    beep(600, 150)
    beep(800, 150)
    beep(1000, 300)
    blink(led_green, 3, 100)

print("Dokme ra feshar bede ta show shoroo shavad!")

while True:
    if button1.value() == 0:     # pull-up: feshorde = 0
        show()
        time.sleep_ms(200)       # debounce-e sade az term 1
