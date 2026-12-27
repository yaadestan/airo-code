# Term 4 - Session 10 - Stage C: robot-e farman-pazir (noskheye ba robot-e term 3)
# hamun maghz + hamun list-e sefid; faghat dast-o-pa avaz shode: robot.py!
# imeni-ye jalase 5: har harekat yek pulse-e kutah - tavaghof-e pishfarz
# robot.py bayad rooye bord bashad; ejraye standalone: in file -> main.py
import network
import socket
import urequests
import json
import robot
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

ALLOWED = ["forward", "backward", "left", "right", "stop", "dance"]

RULES = """You are the brain of a small two-wheel robot built on ESP32.
The user command may be in Persian, Finglish or English.
Reply with ONE line of raw JSON only, no code fences, no extra words:
{"action": "NAME"}
NAME must be EXACTLY one of:
forward, backward, left, right, stop, dance
If the command matches none of them, reply: {"action": "unknown"}
User command: """

SPEED = 600
BURST = 0.5        # jalase 5: har farman yek pulse-e kutah = tavaghof-e pishfarz
TURN_BURST = 0.25  # baraye pichidan: pulse-e kutahtar = kontrol-e daghightar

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
    # faghat action-haye list-e sefid: harekat-haye pulse-i (imeni-ye jalase 5)
    if action == "forward":
        robot.forward_time(SPEED, BURST)
    elif action == "backward":
        robot.backward_time(SPEED, BURST)
    elif action == "left":
        robot.turn_left_time(SPEED, TURN_BURST)
    elif action == "right":
        robot.turn_right_time(SPEED, TURN_BURST)
    elif action == "stop":
        robot.stop()   # tavaghof-e ezterari - adat-e khub (jalase 5)
    elif action == "dance":
        robot.turn_left_time(600, 0.15)
        robot.turn_right_time(600, 0.3)
        robot.turn_left_time(600, 0.15)

def get_command(request):
    # matn-e farman ra az URL biroon mikeshad: GET /ask?cmd=matn HTTP/1.1
    if "GET /ask" not in request:
        return ""                    # favicon va darkhast-haye digar: farman nist
    start = request.find("cmd=")
    if start == -1:
        return ""
    start = start + 4
    end = request.find(" ", start)
    cmd = request[start:end]
    cmd = cmd.replace("+", " ")
    return cmd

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

s = socket.socket()
s.bind(("0.0.0.0", 80))
s.listen(1)
print("robot-e farman-pazir amade ast!")

while True:
    conn, addr = s.accept()
    request = str(conn.recv(1024))

    command = get_command(request)
    if command == "":
        answer = "montazer-e farman-e to..."
    else:
        print("farman:", command)
        try:
            action = ask_ai(command)
        except OSError:
            action = "unknown"
            print("khata dar tamas ba AI - internet va kelid ra check kon")
        print("action:", action)
        if action == "unknown":
            answer = "in farman ra balad nistam!"
        else:
            do_action(action)
            answer = "anjam shod: " + action

    html = f"""<!DOCTYPE html>
<html>
<head>
  <meta name="viewport" content="width=device-width">
  <title>AIRO Robot</title>
</head>
<body>
  <h1>AIRO Smart Robot</h1>
  <form action="/ask">
    <input name="cmd" placeholder="farman-e to...">
    <input type="submit" value="BEFEREST">
  </form>
  <p>Javab: <b>{answer}</b></p>
</body>
</html>"""

    conn.send("HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n")
    conn.sendall(html)
    conn.close()
