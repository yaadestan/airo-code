# Term 4 - Session 02 - JSON: pasokh ra ba kelid bekhan (data["key"])
# SSID/PASSWORD felan tooye code - jalase 6 rah-e amntar (file-e joda) ra yad migirim
import network
import time
import urequests

SSID = "NAME_SHABAKE_TO"
PASSWORD = "PASSWORD_SHABAKE"

# URL-e service-e zaman-e jahani
URL = "https://timeapi.io/api/Time/current/zone?timeZone=Etc/UTC"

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

r = urequests.get(URL)
data = r.json()   # matn-e JSON -> dictionary-e Python
r.close()

print(f"saat-e jahani (UTC): {data['time']}")
print(f"tarikh: {data['date']}")
print(f"rooz-e hafte: {data['dayOfWeek']}")
