# Term 4 - Session 10 - noskheye console-i: baraye test-e bedoon-e gooshi
# farman ra dar Shell type kon -> AI -> list-e sefid -> ejra
from machine import Pin, PWM, I2C
import network
import urequests
import json
import ssd1306
import secrets
import gc
import time

# address + esm-e model: gahi avaz mishavand (404 = esm-e model avaz shode)
GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent"

# kelid dar header miravad - daghighan olgu-ye jalase 9
HEADERS = {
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

ALLOWED = ["red_on", "red_off", "yellow_on", "yellow_off",
           "green_on", "green_off", "beep", "all_off"]

RULES = """You are the brain of a desk assistant device built on ESP32.
The user command may be in Persian, Finglish or English.
Reply with ONE line of raw JSON only, no code fences, no extra words:
{"action": "NAME"}
NAME must be EXACTLY one of:
red_on, red_off, yellow_on, yellow_off, green_on, green_off, beep, all_off
If the command matches none of them, reply: {"action": "unknown"}
User command: """

led_red = Pin(25, Pin.OUT)
led_yellow = Pin(26, Pin.OUT)
led_green = Pin(27, Pin.OUT)
buzzer = PWM(Pin(4), freq=880, duty=0)
i2c = I2C(0, scl=Pin(22), sda=Pin(21))
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

def ask_ai(command):
    # farman-e azad -> Gemini -> faghat esm-e yek action
    gc.collect()   # jalase 9: ghabl az har tamas hafeze ra tamiz kon!
    body = {"contents": [{"parts": [{"text": RULES + command}]}],
            "safetySettings": SAFETY}
    r = urequests.post(GEMINI_URL, headers=HEADERS,
                       data=json.dumps(body))
    try:
        data = r.json()
    except ValueError:
        r.close()
        return "unknown"     # javab aslan JSON nabud
    r.close()
    text = data["candidates"][0]["content"]["parts"][0]["text"]
    # jarrahi-ye reshte: faghat az avalin { ta avalin } (zedd-e code fence)
    start = text.find("{")
    end = text.find("}")
    if start == -1 or end == -1:
        return "unknown"
    try:
        answer = json.loads(text[start:end + 1])
        action = answer["action"]
    except ValueError:
        return "unknown"     # javab JSON-e salem nabud -> radd
    except KeyError:
        return "unknown"     # JSON bood vali action nadasht -> radd
    if action in ALLOWED:
        return action        # e'tebar-sanji: faghat az list-e sefid!
    return "unknown"         # har chiz-e digar -> radd (hatta agar AI esrar kard)

def do_action(action):
    # inja faghat action-haye list-e sefid miresand - ejra, bedoon-e sorprize
    if action == "red_on":
        led_red.value(1)
    elif action == "red_off":
        led_red.value(0)
    elif action == "yellow_on":
        led_yellow.value(1)
    elif action == "yellow_off":
        led_yellow.value(0)
    elif action == "green_on":
        led_green.value(1)
    elif action == "green_off":
        led_green.value(0)
    elif action == "beep":
        buzzer.duty(512)
        time.sleep(0.3)
        buzzer.duty(0)
    elif action == "all_off":
        led_red.value(0)
        led_yellow.value(0)
        led_green.value(0)
        buzzer.duty(0)

wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(secrets.WIFI_SSID, secrets.WIFI_PASS)
print("dar hal-e ettesal be WiFi...")
tries = 0
while not wlan.isconnected() and tries < 15:
    time.sleep(1)
    tries = tries + 1
if wlan.isconnected():
    print("vasl shod! IP:", wlan.ifconfig()[0])
else:
    print("vasl nashod - WiFi ra ba code-haye jalase 1 check kon")

oled.fill(0)
oled.text("AIRO ASSISTANT", 0, 0)
oled.text("READY!", 0, 20)
oled.show()
print("dastyar-e console-i amade ast! farman bede:")

while True:
    command = input("farman-e to: ")
    if command != "":
        try:
            action = ask_ai(command)
        except OSError:
            action = "unknown"
            print("khata dar tamas ba AI - internet va kelid ra check kon")
        print("action:", action)
        if action == "unknown":
            print("in farman ra balad nistam!")
        else:
            do_action(action)
        oled.fill(0)
        oled.text("AIRO ASSISTANT", 0, 0)
        oled.text(action, 0, 20)
        oled.show()
