# Term 4 - Session 02 - saat-e interneti rooye OLED - har 60 sanie update
# ghanun-e talayi: r.close() ra hazf nakon! (sini ra pas bede)
from machine import Pin, I2C
import ssd1306
import network
import time
import urequests

SSID = "NAME_SHABAKE_TO"
PASSWORD = "PASSWORD_SHABAKE"

# URL-e service-e zaman-e jahani
URL = "https://timeapi.io/api/Time/current/zone?timeZone=Etc/UTC"

i2c = I2C(0, scl=Pin(22), sda=Pin(21))
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

def connect_wifi():
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    if not wlan.isconnected():
        print(f"dar hale etesal be {SSID} ...")
        wlan.connect(SSID, PASSWORD)
        tries = 0
        while not wlan.isconnected() and tries < 15:
            time.sleep(1)
            tries = tries + 1
    if wlan.isconnected():
        print(f"vasl! IP: {wlan.ifconfig()[0]}")
    else:
        print("vasl nashod - aval WiFi ra ba code-haye jalase 1 check kon")

connect_wifi()

while True:
    try:
        r = urequests.get(URL)
        try:
            data = r.json()
        except ValueError:
            data = {}   # javab aslan JSON nabud
        r.close()   # aval sini ra pas bede, bad sar-e forsat bekhor!
        oled.fill(0)
        oled.text("AIRO NET CLOCK", 0, 0)
        oled.text("UTC  " + data["time"], 0, 24)
        oled.text(data["date"], 0, 40)
        oled.show()
        print(f"update shod: {data['time']}")
    except OSError:
        print("moshkel-e shabake - dor-e bad dobare talash mikonim")
    except KeyError:
        print("javab-e service ajib bud - dor-e bad dobare talash mikonim")
    time.sleep(60)   # har 1 daghighe yek sefaresh - moadab bash!
