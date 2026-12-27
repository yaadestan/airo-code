# Term 4 - Session 10 - Stage B: maghz-e AI - farman-e azad -> action-e sabet
# ghanun-e talayi-ye emrooz: AI faghat PISHNAHAD midahad; list-e sefid TASMIM migirad!
import network
import urequests
import json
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

# list-e sefid: TANHA farman-hayi ke ejaze-ye ejra darand
ALLOWED = ["red_on", "red_off", "yellow_on", "yellow_off",
           "green_on", "green_off", "beep", "all_off"]

# prompt-e mohandesi-shode: ghafas-e JSON baraye javab-e AI
RULES = """You are the brain of a desk assistant device built on ESP32.
The user command may be in Persian, Finglish or English.
Reply with ONE line of raw JSON only, no code fences, no extra words:
{"action": "NAME"}
NAME must be EXACTLY one of:
red_on, red_off, yellow_on, yellow_off, green_on, green_off, beep, all_off
If the command matches none of them, reply: {"action": "unknown"}
User command: """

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

# --- test-e maghz: hanooz na server darim, na sim-keshi ---
TESTS = ["cheragh-e ghermez ro roshan kon",
         "green light off please",
         "ye boogh bezan",
         "hame chiz khamush",
         "cheragh-e sabz ro cheshmak bezan"]

for t in TESTS:
    action = ask_ai(t)
    print(t, "->", action)
    time.sleep(2)   # ehteram be rate limit (jalase 6)
