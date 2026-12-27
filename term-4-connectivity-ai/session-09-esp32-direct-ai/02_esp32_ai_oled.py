# Term 4 - Session 09 - dastgah-e mostaghel: "jomle-ye rooz" az AI rooye OLED
# dokme-ye EN (reset) = jomle-ye jadid! - roye ESP32 (MicroPython)
from machine import Pin, I2C
import ssd1306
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

i2c = I2C(0, scl=Pin(22), sda=Pin(21))
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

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

def show_on_oled(text):
    # matn-e boland ra ba slicing be khat-haye 16-harfi bebor
    oled.fill(0)
    oled.text("AIRO AI:", 0, 0)
    y = 16
    for start in range(0, len(text), 16):
        if y <= 56:
            line = text[start:start + 16]
            oled.text(line, 0, y)
            y = y + 8
    oled.show()

def ask_ai(prompt):
    # yek tamas-e kamel ba hame-ye zereh-ha: hafeze + shabake + parse
    body = {
        "contents": [
            {"parts": [{"text": prompt}]}
        ],
        "safetySettings": SAFETY,
    }
    gc.collect()   # jaru-ye hafeze ghabl az har tamas
    try:
        r = urequests.post(URL, headers=headers, data=json.dumps(body))
        try:
            data = r.json()
        except ValueError:
            data = {}   # javab aslan JSON nabud
        r.close()   # sini ra pas bede!
    except OSError:
        return "NET ERROR - RETRY"   # jadde kharab bud (ECONNABORTED va dustan)
    except MemoryError:
        gc.collect()
        return "MEMORY FULL"
    try:
        return data["candidates"][0]["content"]["parts"][0]["text"]
    except KeyError:
        print(data)   # karagah: bebin vaghean che amade
        return "NO ANSWER (error/filter)"

connect_wifi()
show_on_oled("thinking...")

# ghaleb-e javab: English, yek khat, kutah - ham font-e OLED razi, ham hafeze!
prompt = "Give one short motivational sentence for a teenage robot builder. English only, ONE line, maximum 60 characters, no quotes."

quote = ask_ai(prompt)
print("javab:", quote)
show_on_oled(quote)
print("tamam! dokme-ye EN (reset) = jomle-ye jadid")
