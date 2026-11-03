# Term 4 - Session 01 - cheragh-e etesal: cheshmak yani talash, sabet yani vasl
from machine import Pin
import network
import time

SSID = "NAME_SHABAKE_TO"
PASSWORD = "PASSWORD_SHABAKE"

led = Pin(25, Pin.OUT)   # haman LED-e ghermez-e term 1

wlan = network.WLAN(network.STA_IF)
wlan.active(True)
print(f"dar hale etesal be {SSID} ...")
wlan.connect(SSID, PASSWORD)

tries = 0
while not wlan.isconnected() and tries < 15:
    led.value(1)          # cheshmak-e aram: dar hale talash
    time.sleep(0.2)
    led.value(0)
    time.sleep(0.8)
    tries = tries + 1

if wlan.isconnected():
    led.value(1)          # roshan-e sabet = vasl!
    print("vasl shod!")
    print(f"IP-e bord: {wlan.ifconfig()[0]}")
else:
    led.value(0)          # khamush = nashod - karagah ra ejra kon
    print(f"vasl nashod. code-e vaziat: {wlan.status()}")
