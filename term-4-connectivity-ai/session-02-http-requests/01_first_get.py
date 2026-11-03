# Term 4 - Session 02 - avalin GET: yek sefaresh be internet
# SSID/PASSWORD felan tooye code - jalase 6 rah-e amntar (file-e joda) ra yad migirim
import network
import time
import urequests

SSID = "NAME_SHABAKE_TO"
PASSWORD = "PASSWORD_SHABAKE"

# URL-e service-e zaman-e jahani
URL = "https://timeapi.io/api/Time/current/zone?timeZone=Etc/UTC"

def connect_wifi():
    # haman code-e jalase 1, dar ghalebe yek tabe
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

print("dar hale ferestadan-e sefaresh (GET)...")
r = urequests.get(URL)
print(f"status code: {r.status_code}")
print("---- matn-e pasokh ----")
print(r.text)
r.close()   # dar-e etesal ra hatman beband - hafeze-ye ESP32 kam ast!
