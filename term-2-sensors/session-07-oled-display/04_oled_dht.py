# Term 2 - Session 07 - safhe havashenasi kuchak: DHT11 rooye OLED
from machine import Pin, I2C
import ssd1306
import dht
import time

i2c = I2C(0, scl=Pin(22), sda=Pin(21))
oled = ssd1306.SSD1306_I2C(128, 64, i2c)
sensor = dht.DHT11(Pin(16))

while True:
    try:
        sensor.measure()
        t = sensor.temperature()
        h = sensor.humidity()
        oled.fill(0)
        oled.text("MINI WEATHER", 0, 0)
        oled.text(f"TEMP: {t} C", 0, 20)
        oled.text(f"HUM:  {h} %", 0, 35)
        oled.show()
        print("Temp:", t, "Hum:", h)
    except OSError:
        # kamarband imeni: barname ba khataye sensor nemimirad
        oled.fill(0)
        oled.text("SENSOR ERROR!", 0, 20)
        oled.text("CHECK WIRING", 0, 35)
        oled.show()
        print("Khata dar khandan sensor! sim-keshi ra check kon")
    time.sleep(2)  # DHT11 kond ast: har 2 sanie yek bar
