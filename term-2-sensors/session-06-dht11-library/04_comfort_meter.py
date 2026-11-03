# Term 2 - Session 06 - comfort meter: LED sabz/zard/ghermez + beep baraye garma
from machine import Pin, PWM
import dht
import time

sensor = dht.DHT11(Pin(16))

led_red = Pin(25, Pin.OUT)
led_yellow = Pin(26, Pin.OUT)
led_green = Pin(27, Pin.OUT)

buzzer = PWM(Pin(4))
buzzer.duty(0)  # avale kar saket bash

# "pich-haye tanzim" dastgah
COMFORT_MIN = 20
COMFORT_MAX = 27
HOT_LIMIT = 32

def set_lights(red, yellow, green):
    # har vorudi: 1 yani roshan, 0 yani khamush
    led_red.value(red)
    led_yellow.value(yellow)
    led_green.value(green)

def beep(freq_hz, duration_ms):
    buzzer.freq(freq_hz)
    buzzer.duty(512)
    time.sleep_ms(duration_ms)
    buzzer.duty(0)

while True:
    try:
        sensor.measure()
        t = sensor.temperature()
        h = sensor.humidity()
        print(f"Temp: {t} C   Hum: {h} %")
        if t >= HOT_LIMIT:
            set_lights(1, 0, 0)   # ghermez: kheyli garm!
            beep(880, 150)
        elif t >= COMFORT_MIN and t <= COMFORT_MAX:
            set_lights(0, 0, 1)   # sabz: rahat
        else:
            set_lights(0, 1, 0)   # zard: beynabein
    except OSError:
        print("Khata dar khandan sensor! sim-keshi ra check kon")
    time.sleep(2)
