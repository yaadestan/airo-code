# Term 4 - Session 04 - dashboard-e nahayi: refresh-e khodkar + zereh-e try/except
# ghanun-e talayi: server hich vaght nabayad bemirad - hatta vaghti sensor mimirad!
from machine import Pin, ADC
import network
import socket
import dht
import time

WIFI_SSID = "esm-e-wifi-khodet"     # <- esm-e WiFi-e khane-ye khodet
WIFI_PASS = "password-e-wifi"       # <- jalase 6: in be secrets.py miravad!

LIGHT_THRESHOLD = 30    # zir-e in darsad -> TARIK (mesle astane-ye Term 2)

sensor = dht.DHT11(Pin(16))
ldr = ADC(Pin(35))
ldr.atten(ADC.ATTN_11DB)

wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(WIFI_SSID, WIFI_PASS)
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
print("dashboard amade ast!")

while True:
    conn, addr = s.accept()
    request = str(conn.recv(1024))

    # khandan-e DHT11 ba zereh: agar khata dad, dashboard zende mimanad
    try:
        sensor.measure()
        temp_text = f"{sensor.temperature()} C"
        hum_text = f"{sensor.humidity()} %"
    except Exception:   # OSError va ham checksum error
        temp_text = "---"
        hum_text = "---"

    light_pct = ldr.read() * 100 // 4095
    if light_pct < LIGHT_THRESHOLD:
        light_status = "TARIK"
    else:
        light_status = "ROSHAN"

    html = f"""<!DOCTYPE html>
<html>
<head>
  <meta name="viewport" content="width=device-width">
  <meta http-equiv="refresh" content="5">
  <title>AIRO Dashboard</title>
</head>
<body>
  <h1>AIRO Sensor Dashboard</h1>
  <p>Temperature: <b>{temp_text}</b></p>
  <p>Humidity: <b>{hum_text}</b></p>
  <p>Light: <b>{light_pct} %</b> ({light_status})</p>
</body>
</html>"""

    conn.send("HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n")
    conn.sendall(html)
    conn.close()
