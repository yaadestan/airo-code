# Term 4 - Session 03 - web server: control-e LED az morurgar-e goshi
# masir-e URL: /on -> roshan, /off -> khamush
from machine import Pin
import network
import socket
import time

SSID = "NAME_SHABAKE_TO"
PASSWORD = "PASSWORD_SHABAKE"

led = Pin(25, Pin.OUT)   # LED + moghavemat 220 rooye GPIO 25

html = """<html>
<head><title>AIRO LED</title></head>
<body>
<h1>Cheragh-e man</h1>
<p><a href="/on" style="font-size:60px">ON</a></p>
<p><a href="/off" style="font-size:60px">OFF</a></p>
</body>
</html>
"""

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
        print(f"in address ra dar goshi bezan: http://{wlan.ifconfig()[0]}")
    else:
        print("vasl nashod - aval WiFi ra ba code-haye jalase 1 check kon")

connect_wifi()

s = socket.socket()
s.bind(("0.0.0.0", 80))
s.listen(1)
print("server-e LED amade ast!")

while True:
    conn, client = s.accept()
    request = str(conn.recv(1024))
    if "GET /on" in request:
        led.value(1)
        print("LED roshan shod")
    if "GET /off" in request:
        led.value(0)
        print("LED khamush shod")
    conn.send("HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n")
    conn.sendall(html)
    conn.close()
