# Term 2 - Session 07 - knob meter: adad pot + navar graphic rooye OLED
from machine import Pin, I2C, ADC
import ssd1306
import time

i2c = I2C(0, scl=Pin(22), sda=Pin(21))
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

pot = ADC(Pin(34))
pot.atten(ADC.ATTN_11DB)  # bedune in, faghat ta hodud 1 volt mikhanad

def map_value(x, in_min, in_max, out_min, out_max):
    # tabdil adad az yek baze be baze dige
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min

while True:
    raw = pot.read()  # 0 ta 4095
    bar_w = map_value(raw, 0, 4095, 0, 128)  # arze navar: 0 ta 128 pixel
    oled.fill(0)
    oled.text("KNOB METER", 0, 0)
    oled.text(f"RAW: {raw}", 0, 20)
    oled.fill_rect(0, 40, bar_w, 10, 1)  # mostatil por: x, y, arz, ertefa, rang
    oled.show()
    time.sleep_ms(100)
