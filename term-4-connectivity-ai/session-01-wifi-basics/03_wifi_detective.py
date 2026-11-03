# Term 4 - Session 01 - karagah-e etesal: tarjome-ye status code ha
import network
import time

SSID = "NAME_SHABAKE_TO"
PASSWORD = "in password amdan ghalat ast"

def explain_status(code):
    # code-e adadi ra be zaban-e adamizad tarjome mikonad
    if code == network.STAT_GOT_IP:
        print("vasl shod va IP gereft!")
    elif code == network.STAT_WRONG_PASSWORD:
        print("password ghalat ast!")
    elif code == network.STAT_NO_AP_FOUND:
        print("shabake-i ba in esm dide nashod (esm ghalat? 5GHz?)")
    elif code == network.STAT_CONNECTING:
        print("hanooz dar hale talash...")
    else:
        print(f"vaziat: {code} (code-e digar)")

wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(SSID, PASSWORD)

tries = 0
while not wlan.isconnected() and tries < 15:
    time.sleep(1)
    explain_status(wlan.status())
    tries = tries + 1
