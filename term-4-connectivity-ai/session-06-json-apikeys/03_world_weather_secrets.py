# Term 4 - Session 06 - noskhe-ye nahayi: secrets.py + update-e moadab (rate limit!)
# ghabl az ejra: secrets.py bayad ba meghdar-haye vaghei rooye bord bashad
from machine import Pin, I2C
import network
import urequests
import ssd1306
import secrets
import time

# mokhtasat-e Tokyo - mokhtasat-e shahr-e khodet ra az app-e naghshe bardar
URL = "https://api.open-meteo.com/v1/forecast?latitude=35.7&longitude=139.7&current_weather=true"
UPDATE_SECONDS = 600   # har 10 daghighe yek bar - be rate limit ehteram bogzar!

i2c = I2C(0, scl=Pin(22), sda=Pin(21))
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(secrets.WIFI_SSID, secrets.WIFI_PASS)   # ramz az khane-ye amn
print("dar hal-e ettesal be WiFi...")
tries = 0
while not wlan.isconnected() and tries < 15:
    time.sleep(1)
    tries = tries + 1
if wlan.isconnected():
    print("vasl shod! IP:", wlan.ifconfig()[0])
else:
    print("vasl nashod - WiFi ra ba code-haye jalase 1 check kon")

while True:
    try:
        r = urequests.get(URL)
        try:
            data = r.json()
        except ValueError:
            data = {}   # javab aslan JSON nabud
        r.close()
        weather = data["current_weather"]
        temp = weather["temperature"]
        wind = weather["windspeed"]
        print(f"Temp: {temp} C | Wind: {wind} km/h")
        oled.fill(0)
        oled.text("WORLD WEATHER", 0, 0)
        oled.text(f"TEMP: {temp} C", 0, 20)
        oled.text(f"WIND: {wind}", 0, 35)
        oled.show()
    except OSError:
        print("khata dar ettesal! update-e ba'di ra emtehan mikonam")
        oled.fill(0)
        oled.text("NET ERROR!", 0, 20)
        oled.show()
    except KeyError:
        print("javab-e service ajib bud! update-e ba'di ra emtehan mikonam")
    time.sleep(UPDATE_SECONDS)
