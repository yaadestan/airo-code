# Term 5 - Session 08 - Path B: eskelet-e "dastyar-e hooshmand-e otagh" (MicroPython)
# Milestone 1: WiFi vasl + web server-e zende + safhe-ye "zende-am" dar gooshi
# chera MicroPython? kol-e jabe-abzar-e web/AI ra term 4 ba hamin zaban sakhti!
import network
import socket
import time
from machine import Pin

from secrets import WIFI_SSID, WIFI_PASS   # secrets.py joda - term 4 j6

led_alert = Pin(25, Pin.OUT)   # LED-e ghermez: felan cheragh-e "darkhast resid"

# ---------- sensor-ha: placeholder (jalase 9 vaghei mishavand) ----------
def read_temp_hum():
    # TODO (jalase 9): DHT11 rooye GPIO 16
    return (0, 0)

def read_light():
    # TODO (jalase 9): LDR rooye GPIO 35 (0..4095)
    return 0

def read_distance_cm():
    # TODO (jalase 9): HC-SR04 (TRIG=5, ECHO=18)
    return -1

def ask_ai(question):
    # TODO (jalase 9): olgu-ye Gemini-e term 4 j9
    return "AI dar Milestone 2 vasl mishavad"

def build_page():
    # felan faghat yek safhe-ye sade - dashboard-e vaghei dar jalase 9
    html = """<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>AIRO</title></head>
<body style="font-family:sans-serif;text-align:center">
<h1>Dastyar-e otagh: zende-am!</h1>
<p>Milestone 1 pass shod - Path B</p>
</body></html>"""
    return html

# ---------- WiFi (term 4 j1) ----------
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
print("in IP ra dar morurgar-e gooshi bezan (gooshi rooye HAMIN shabake bashad)")

# ---------- web server (term 4 j3) ----------
addr = socket.getaddrinfo("0.0.0.0", 80)[0][-1]
server = socket.socket()
server.bind(addr)
server.listen(1)
print("server amade ast - Milestone 1: tapesh-e ghalb!")

while True:
    conn, client = server.accept()
    request = conn.recv(1024)
    led_alert.value(1)   # cheshmak: yek nafar safhe ra did
    conn.send("HTTP/1.1 200 OK\r\nContent-Type: text/html; charset=utf-8\r\n\r\n")
    conn.send(build_page())
    conn.close()
    led_alert.value(0)
