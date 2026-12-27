# Term 4 - Session 04 - dashboard-e paye: safhe-ye HTML ba adad-haye zende (refresh dasti)
# DHT11 -> GPIO 16 | LDR -> GPIO 35 (maghsam-e voltage ba moghavemat 10k)
from machine import Pin, ADC
import network
import socket
import dht
import time

WIFI_SSID = "esm-e-wifi-khodet"     # <- esm-e WiFi-e khane-ye khodet
WIFI_PASS = "password-e-wifi"       # <- jalase 6: in be secrets.py miravad!

sensor = dht.DHT11(Pin(16))
ldr = ADC(Pin(35))
ldr.atten(ADC.ATTN_11DB)

# --- ettesal be WiFi (az jalase 1) ---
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

# --- web server (se khat-e hamishegi-e jalase 3) ---
s = socket.socket()
s.bind(("0.0.0.0", 80))
s.listen(1)
print("server amade ast. IP-e bala ra dar morurgar-e gushi baz kon.")

while True:
    conn, addr = s.accept()
    request = str(conn.recv(1024))   # darkhast ra migirim (fe'lan kari ba mohtavayash nadarim)

    # sense: khandan-e sensor-ha baraye hamin darkhast
    sensor.measure()
    t = sensor.temperature()
    h = sensor.humidity()
    light_pct = ldr.read() * 100 // 4095

    html = f"""<!DOCTYPE html>
<html>
<head>
  <meta name="viewport" content="width=device-width">
  <title>AIRO Dashboard</title>
</head>
<body>
  <h1>AIRO Sensor Dashboard</h1>
  <p>Temperature: <b>{t} C</b></p>
  <p>Humidity: <b>{h} %</b></p>
  <p>Light: <b>{light_pct} %</b></p>
</body>
</html>"""

    conn.send("HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n")
    conn.sendall(html)
    conn.close()
