# Term 5 - Session 10 - Path B: Milestone 3 - payedari (noskheye nahayi-e nemayesh)
# jadid nesbat be jalase 9: hoshdar-e HAMISHE-bidar (timeout rooye accept),
# gozaresh-e AI ba kamarband-e imeni, bastan-e zemanat-shode-ye ertebat-ha,
# va khod-darmani-e WiFi
import network
import socket
import time
import dht
import machine
import urequests
import json
import gc
from machine import Pin, ADC

from secrets import WIFI_SSID, WIFI_PASS, GEMINI_API_KEY

# ---------- pin-ha (pin-map-e sabet) ----------
sensor_dht = dht.DHT11(Pin(16))
ldr = ADC(Pin(35))
ldr.atten(ADC.ATTN_11DB)
trig = Pin(5, Pin.OUT)
echo = Pin(18, Pin.IN)
buzzer = machine.PWM(Pin(4), freq=1000, duty=0)
led_alert = Pin(25, Pin.OUT)

# ---------- pich-haye tanzim (nahayi - az daftarche!) ----------
AI_MODEL = "gemini-flash-latest"   # esm-e model ba zaman avaz mishavad: ghabl az ejra check kon
TEMP_ON = 31
TEMP_OFF = 29
VISIT_CM = 40

alarm_on = False
visitors = 0
someone_there = False
last_report = ""   # akharin gozaresh-e AI (baraye sarfe-juyi dar sahmiye)
last_report_time = 0

# filtr-e imeni-ye Gemini: sakht-giri-tarin halat (term 4 j7)
SAFETY = [
    {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_LOW_AND_ABOVE"},
    {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_LOW_AND_ABOVE"},
    {"category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_LOW_AND_ABOVE"},
    {"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_LOW_AND_ABOVE"},
]

# ---------- sensor-ha (term 2) ----------
def read_temp_hum():
    try:
        sensor_dht.measure()
        return (sensor_dht.temperature(), sensor_dht.humidity())
    except Exception:   # OSError va ham checksum error
        return (-1, -1)   # -1 yani "in bar nashod"

def read_light():
    return ldr.read()

def read_distance_cm():
    trig.value(0)
    time.sleep_us(2)
    trig.value(1)
    time.sleep_us(10)
    trig.value(0)
    t = machine.time_pulse_us(echo, 1, 30000)
    if t < 0:
        return -1
    return t // 58

def beep(times):
    for i in range(times):
        buzzer.duty(512)
        time.sleep(0.12)
        buzzer.duty(0)
        time.sleep(0.08)

def check_alerts(temp, dist):
    # hoshdar ba hysteresis (term 2 j4) + shomarande-ye raft-o-amad
    global alarm_on, visitors, someone_there
    if alarm_on == False and temp >= TEMP_ON:
        alarm_on = True
        beep(3)
        print("HOSHDAR: otagh kheyli garm ast!")
    if alarm_on == True and temp >= 0 and temp <= TEMP_OFF:
        alarm_on = False
        print("hoshdar tamam: dama bargasht be mahdude-ye khoob")
    if alarm_on:
        led_alert.value(1)
    else:
        led_alert.value(0)

    if dist > 0 and dist < VISIT_CM and someone_there == False:
        someone_there = True
        visitors = visitors + 1
    if (dist < 0 or dist >= VISIT_CM) and someone_there == True:
        someone_there = False

# ---------- AI (olgu-ye term 4 j9) ----------
def ask_ai(question):
    gc.collect()
    url = "https://generativelanguage.googleapis.com/v1beta/models/" + AI_MODEL + ":generateContent"
    body = {"contents": [{"parts": [{"text": question}]}],
            "safetySettings": SAFETY}
    headers = {"Content-Type": "application/json", "x-goog-api-key": GEMINI_API_KEY}
    r = urequests.post(url, headers=headers, data=json.dumps(body))
    try:
        data = r.json()
    except ValueError:
        data = {}   # javab aslan JSON nabud
    r.close()
    answer = data["candidates"][0]["content"]["parts"][0]["text"]
    return answer

def build_report_prompt(temp, hum, light, dist):
    p = "You are a friendly room assistant for a teenager."
    p = p + " Room data: temperature=" + str(temp) + " C, humidity=" + str(hum) + " %,"
    p = p + " light=" + str(light) + " (0=dark, 4095=bright),"
    p = p + " visitors so far=" + str(visitors) + "."
    p = p + " Write a short warm report in PERSIAN (2-3 sentences) with one tip."
    return p

def safe_report(temp, hum, light, dist):
    # gozaresh-e AI ba kamarband-e imeni (payedari-e j10)
    global last_report, last_report_time
    # refresh-e safhe-ye /report ta 1 daghighe tamas-e tazei nemizanad
    if last_report != "" and time.time() - last_report_time < 60:
        return last_report
    try:
        answer = ask_ai(build_report_prompt(temp, hum, light, dist))
        answer = answer.replace("*", "")   # tamizkari-e javab (term 4 j10)
        last_report = answer
        last_report_time = time.time()
        return answer
    except OSError:
        return "gozaresh dar dastres nist - internet ya server-e AI moshkel darad"
    except:
        gc.collect()
        return "yek moshkel-e gheyre-montazere pish amad - dobare talash kon"

# ---------- safhe-ha ----------
def build_page(temp, hum, light, dist):
    html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>AIRO</title>
<meta http-equiv="refresh" content="5"></head>
<body style="font-family:sans-serif;text-align:center;background:#111;color:#eee">
<h1>Dastyar-e otagh</h1>
<p>Dama: {temp} C | Rotubat: {hum} %</p>
<p>Noor: {light} / 4095</p>
<p>Fasele: {dist} cm | Raft-o-amad: {visitors}</p>
<p>Hoshdar-e garma: {alarm_on}</p>
<p><a href="/report">gozaresh-e AI begir</a></p>
</body></html>"""
    return html

def report_page(text):
    html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>AIRO report</title></head>
<body style="font-family:sans-serif;text-align:center;background:#111;color:#eee">
<h1>Gozaresh-e AI</h1>
<p dir="rtl" style="font-size:1.2em;max-width:600px;margin:auto">{text}</p>
<p><a href="/">bargasht be dashboard</a></p>
</body></html>"""
    return html

# ---------- WiFi ----------
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(WIFI_SSID, WIFI_PASS)
print("dar hal-e vasl shodan be WiFi...")
tries = 0
while not wlan.isconnected() and tries < 30:   # hadaksar 15 sanie
    time.sleep(0.5)
    tries = tries + 1
if wlan.isconnected():
    print("vasl shod! IP:", wlan.ifconfig()[0])
else:
    print("vasl nashod - SSID va ramz ra dar secrets.py check kon")

def wifi_check():
    # khod-darmani: agar WiFi oftad, khodemun bargardim (edge case - j10)
    if wlan.isconnected():
        return
    print("WiFi ghat shod - talash baraye ettesal-e dobare...")
    wlan.connect(WIFI_SSID, WIFI_PASS)
    count = 0
    while not wlan.isconnected() and count < 20:
        time.sleep(0.5)
        count = count + 1

# ---------- server-e paydar ----------
addr = socket.getaddrinfo("0.0.0.0", 80)[0][-1]
server = socket.socket()
server.bind(addr)
server.listen(1)
server.settimeout(2)   # hadaksar 2 sanie montazer bemani (mesl-e timeout-e time_pulse_us!)
print("dastyar-e PAYDAR amade ast - dashboard ra baz kon")

while True:
    wifi_check()
    temp, hum = read_temp_hum()
    light = read_light()
    dist = read_distance_cm()
    check_alerts(temp, dist)   # ghalb-e hoshdar HAMISHE mizanad - hata bi-morurgar!

    try:
        conn, client = server.accept()
    except OSError:
        continue   # kasi nayamad - bargard bala: sensor-ha va hoshdar-ha

    try:
        conn.settimeout(3)   # morurgar-e saket hoshdar ra gir nayandazad
        request = str(conn.recv(1024))
        if "GET /report" in request:
            page = report_page(safe_report(temp, hum, light, dist))
        else:
            page = build_page(temp, hum, light, dist)
        conn.send("HTTP/1.1 200 OK\r\nContent-Type: text/html; charset=utf-8\r\n\r\n")
        conn.sendall(page)
    except OSError:
        print("yek darkhast kharab shod - server zende mimanad")
    conn.close()   # HATMAN bebandim - dars-e bozorg-e emrooz! (neshti-e socket)
    gc.collect()
