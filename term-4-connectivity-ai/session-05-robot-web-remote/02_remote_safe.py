# Term 4 - Session 05 - remote-e amn: tavaghof-e pishfarz ba pulse-haye kutah
# asl-e imeni: agar farmani naresid, robot bayad istade bashad!
# baraye ejra-ye bi-sim: in file ra ba nam-e main.py rooye bord zakhire kon
import network
import socket
import robot
import time

WIFI_SSID = "esm-e-wifi-khodet"     # <- esm-e WiFi-e khane-ye khodet
WIFI_PASS = "password-e-wifi"       # <- jalase 6: in be secrets.py miravad!

SPEED = 600
BURST = 0.5        # har feshar-e dokme: nim sanie harekat, ba'd tavaghof-e khodkar
TURN_BURST = 0.25  # baraye pichidan: pulse-e kutahtar = kontrol-e daghightar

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

html = """<!DOCTYPE html>
<html>
<head>
  <meta name="viewport" content="width=device-width">
  <title>AIRO Remote</title>
</head>
<body>
  <h1>AIRO Robot Remote</h1>
  <p><a href="/forward"><button>JOLO</button></a></p>
  <p>
    <a href="/left"><button>CHAP</button></a>
    <a href="/stop"><button>STOP</button></a>
    <a href="/right"><button>RAST</button></a>
  </p>
  <p><a href="/back"><button>AGHAB</button></a></p>
</body>
</html>"""

s = socket.socket()
s.bind(("0.0.0.0", 80))
s.listen(1)
print("remote-e amn amade ast!")

while True:
    conn, addr = s.accept()
    try:
        request = str(conn.recv(1024))

        # har farman: yek pulse-e kutah - robot khodesh mi-istad (tavaghof-e pishfarz)
        if "GET /forward " in request:
            robot.forward_time(SPEED, BURST)
        elif "GET /back " in request:
            robot.backward_time(SPEED, BURST)
        elif "GET /left " in request:
            robot.turn_left_time(SPEED, TURN_BURST)
        elif "GET /right " in request:
            robot.turn_right_time(SPEED, TURN_BURST)
        elif "GET /stop " in request:
            robot.stop()   # tavaghof-e ezterari - adat-e khub!

        conn.send("HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n")
        conn.sendall(html)
    except OSError:
        robot.stop()   # ertebat vasat-e kar ghat shod: motor-ha ist!
        print("ertebat ghat shod - STOP")
    conn.close()
