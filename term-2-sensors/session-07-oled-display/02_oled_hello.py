# Term 2 - Session 07 - avalin matn rooye OLED + shomarande zende
from machine import Pin, I2C
import ssd1306
import time

i2c = I2C(0, scl=Pin(22), sda=Pin(21))
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

# safhe ra pak kon, matn benevis, bad hatman show!
oled.fill(0)
oled.text("Salam Robot!", 0, 0)
oled.text("Term 2 - S7", 0, 10)
oled.text("128 x 64 pixel", 0, 20)
oled.show()
time.sleep(2)

# shomarande: adad bayad ba str() be matn tabdil shavad
counter = 0
while True:
    oled.fill(0)
    oled.text("Counter:", 0, 0)
    oled.text(str(counter), 0, 20)
    oled.show()
    counter = counter + 1
    time.sleep_ms(500)
