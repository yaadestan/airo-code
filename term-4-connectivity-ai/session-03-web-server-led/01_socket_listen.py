# Term 4 - Session 03 - avalin server: gush bede, sefaresh ra chap kon, salam bede
import network
import socket
import time

SSID = "NAME_SHABAKE_TO"
PASSWORD = "PASSWORD_SHABAKE"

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
        print(f"vasl! address-e server: http://{wlan.ifconfig()[0]}")
    else:
        print("vasl nashod - aval WiFi ra ba code-haye jalase 1 check kon")

connect_wifi()

s = socket.socket()
s.bind(("0.0.0.0", 80))   # rooye dar-e shomare 80 (dar-e web) beshin
s.listen(1)               # gush bede: yek mehman dar nobat kafi ast
print("server amade ast! address-e bala ra dar morurgar-e computer bezan")

while True:
    conn, client = s.accept()   # ta amadan-e mehman, code haminja sabr mikonad
    print(f"mehman amad: {client}")
    request = str(conn.recv(1024))
    print("---- sefaresh-e kham ----")
    print(request)
    conn.send("HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n")
    conn.send("<h1>Salam az ESP32!</h1>")
    conn.close()   # khat-e ekhtesasi-e mehman ra bebandim
