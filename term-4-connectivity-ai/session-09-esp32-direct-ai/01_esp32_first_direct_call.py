# Term 4 - Session 09 - avalin tamas-e MOSTAGHIM: ESP32 -> Gemini (bedune computer!)
# roye ESP32 (MicroPython) - secrets.py bayad ba meghdar-haye vaghei rooye bord bashad
import network
import urequests
import json
import time
import gc
import secrets

# address + esm-e model: gahi avaz mishavand (404 = esm-e model avaz shode)
URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent"

headers = {
    "Content-Type": "application/json",
    "x-goog-api-key": secrets.GEMINI_API_KEY,
}

# filtr-e imeni-ye Gemini: sakht-giri-tarin halat (jalase 7)
SAFETY = [
    {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_LOW_AND_ABOVE"},
    {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_LOW_AND_ABOVE"},
    {"category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_LOW_AND_ABOVE"},
    {"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_LOW_AND_ABOVE"},
]

def connect_wifi():
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    if not wlan.isconnected():
        print(f"dar hale etesal be {secrets.WIFI_SSID} ...")
        wlan.connect(secrets.WIFI_SSID, secrets.WIFI_PASS)
        tries = 0
        while not wlan.isconnected() and tries < 15:
            time.sleep(1)
            tries = tries + 1
    if wlan.isconnected():
        print(f"vasl! IP: {wlan.ifconfig()[0]}")
    else:
        print("vasl nashod - aval WiFi ra ba code-haye jalase 1 check kon")

connect_wifi()

# ghanun-e hafeze 1: javab-e KOTAH bekhah - kole-poshti kuchak ast!
prompt = "In one short English sentence (max 10 words), say hi to a teenage robot builder."

body = {
    "contents": [
        {"parts": [{"text": prompt}]}
    ],
    "safetySettings": SAFETY,
}

gc.collect()   # jaru-ye hafeze: ghabl az tamas, khorde-riz-ha ra jam kon
print("dar hale ferestadan-e POST be AI...")
r = urequests.post(URL, headers=headers, data=json.dumps(body))
print(f"status code: {r.status_code}")
try:
    data = r.json()
except ValueError:
    data = {}   # javab aslan JSON nabud
r.close()   # ghanun-e talayi-e jalase 2: sini ra pas bede!

answer = data["candidates"][0]["content"]["parts"][0]["text"]
print("---- javab-e AI ----")
print(answer)
