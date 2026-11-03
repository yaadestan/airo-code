# Term 4 - Session 06 - havashenasi-e jahani rooye OLED (noskhe-ye dars)
# URL-e service: gahi avaz mishavad
from machine import Pin, I2C
import network
import urequests
import ssd1306
import time

WIFI_SSID = "esm-e-wifi-khodet"
WIFI_PASS = "password-e-wifi"

# mokhtasat-e Tokyo - mokhtasat-e shahr-e khodet ra az app-e naghshe bardar
URL = "https://api.open-meteo.com/v1/forecast?latitude=35.7&longitude=139.7&current_weather=true"

i2c = I2C(0, scl=Pin(22), sda=Pin(21))
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(WIFI_SSID, WIFI_PASS)
print("dar hal-e ettesal be WiFi...")
tries = 0
while not wlan.isconnected() and tries < 15:
    time.sleep(1)
    tries = tries + 1
if wlan.isconnected():
    print("vasl shod! IP:", wlan.ifconfig()[0])
else:
    print("vasl nashod - WiFi ra ba code-haye jalase 1 check kon")

print("gereftan-e ab-o-hava...")
r = urequests.get(URL)
data = r.json()      # javab-e JSON -> dictionary (haman json.loads-e makhfi!)
r.close()            # azad kardan-e hafeze - hamishe!

weather = data["current_weather"]    # ghadam-e 1: keshoo-ye tu-dar-tu
temp = weather["temperature"]        # ghadam-e 2: khod-e adad
wind = weather["windspeed"]
print(f"Temp: {temp} C | Wind: {wind} km/h")

oled.fill(0)
oled.text("TOKYO WEATHER", 0, 0)
oled.text(f"TEMP: {temp} C", 0, 20)
oled.text(f"WIND: {wind}", 0, 35)
oled.show()
