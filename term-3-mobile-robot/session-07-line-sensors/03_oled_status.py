# Term 3 - Session 07 - namayesh-e vaziat-e 3 sensor rooye OLED (ekhtiyari)
# OLED: SDA=21, SCL=22 (Term 2 - S7) | sensor-ha: 34/35/36
from machine import Pin, I2C
import ssd1306
import time

i2c = I2C(0, scl=Pin(22), sda=Pin(21))
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

s_left = Pin(34, Pin.IN)
s_mid = Pin(35, Pin.IN)
s_right = Pin(36, Pin.IN)

BLACK = 1

def is_black(v):
    return v == BLACK

def draw_box(x, sees):
    # jabe-ye por = khat dide shod, jabe-ye khali = zamin-e roshan
    oled.fill_rect(x, 20, 30, 30, 1)
    if not sees:
        oled.fill_rect(x + 2, 22, 26, 26, 0)

while True:
    l = is_black(s_left.value())
    m = is_black(s_mid.value())
    r = is_black(s_right.value())
    oled.fill(0)
    oled.text("LINE STATUS", 20, 5)
    draw_box(10, l)
    draw_box(49, m)
    draw_box(88, r)
    oled.show()
    time.sleep(0.1)
