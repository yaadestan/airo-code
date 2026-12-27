# Term 4 - Session 10 - Stage A: safhe-ye farman - form-e matni rooye web
# hanooz AI dar kar nist: har chi type koni, hamoon ra pas midahad (echo)
# do abzar-e jadid-e reshte: find() va replace()
import network
import socket
import secrets
import time

def get_command(request):
    # matn-e farman ra az URL biroon mikeshad: GET /ask?cmd=matn HTTP/1.1
    if "GET /ask" not in request:
        return ""                    # favicon va darkhast-haye digar: farman nist
    start = request.find("cmd=")     # find: jaygah-e avalin "cmd=" (-1 = nist)
    if start == -1:
        return ""                    # form hanooz ferestade nashode
    start = start + 4                # 4 harf-e "cmd=" ra rad kon
    end = request.find(" ", start)   # avalin fasele-ye bad az matn
    cmd = request[start:end]         # boresh-e reshte (jalase 9)
    cmd = cmd.replace("+", " ")      # browser fasele-ha ra + mikonad!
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
print("safhe-ye farman amade ast!")

while True:
    conn, addr = s.accept()
    request = str(conn.recv(1024))

    command = get_command(request)
    if command == "":
        answer = "montazer-e farman-e to..."
    else:
        answer = command   # Stage A: faghat echo - maghz-e AI dar Stage B!
        print("farman-e daryafti:", command)

    html = f"""<!DOCTYPE html>
<html>
<head>
  <meta name="viewport" content="width=device-width">
  <title>AIRO Assistant</title>
</head>
<body>
  <h1>AIRO Smart Assistant</h1>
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
