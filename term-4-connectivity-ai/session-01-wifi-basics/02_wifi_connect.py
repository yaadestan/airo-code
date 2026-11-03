# Term 4 - Session 01 - etesal be WiFi va gereftan-e IP
# SSID/PASSWORD felan mostaghim tooye code - jalase 6 rah-e amntar (file-e joda) ra yad migirim
import network
import time

SSID = "NAME_SHABAKE_TO"       # esm-e shabake - daghigh, ba hamin horoof-e bozorg/kuchak
PASSWORD = "PASSWORD_SHABAKE"  # password-e WiFi khane

wlan = network.WLAN(network.STA_IF)
wlan.active(True)

print(f"dar hale etesal be {SSID} ...")
wlan.connect(SSID, PASSWORD)

tries = 0
while not wlan.isconnected() and tries < 15:
    print(f"sabr kon... ({tries})")
    time.sleep(1)
    tries = tries + 1

if wlan.isconnected():
    config = wlan.ifconfig()
    print("vasl shod!")
    print(f"IP-e bord: {config[0]}")
else:
    print(f"vasl nashod! code-e vaziat: {wlan.status()}")
