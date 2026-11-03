# Term 2 - Session 09 - metr-e digitali: namayeshe fasele rooye OLED
from machine import Pin, I2C
import ssd1306
import machine
import time

i2c = I2C(0, scl=Pin(22), sda=Pin(21))
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

trig = Pin(5, Pin.OUT)
echo = Pin(18, Pin.IN)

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

while True:
    d = read_distance_cm()
    oled.fill(0)
    oled.text("DISTANCE METER", 0, 0)
    if d < 0:
        oled.text("OUT OF RANGE", 0, 25)
    else:
        oled.text(f"{d} cm", 0, 25)
        # navar: har pixel = 1 cm, bishtar az 128 ra kutah kon
        bar_w = d
        if bar_w > 128:
            bar_w = 128
        oled.fill_rect(0, 45, bar_w, 10, 1)
    oled.show()
    time.sleep_ms(150)
