# Term 3 - Session 07 - chapgar-e vaziat: 3 sensor-e khat
# chap = GPIO 34, vasat = GPIO 35, rast = GPIO 36 (faghat-vorudi)
from machine import Pin
import time

s_left = Pin(34, Pin.IN)
s_mid = Pin(35, Pin.IN)
s_right = Pin(36, Pin.IN)

# rooye module-e man: siyah = 1, sefid = 0
# agar module-e to barax bud, faghat hamin adad ra 0 kon
BLACK = 1

def is_black(v):
    # v khoruji-ye kham-e sensor ast (0 ya 1)
    return v == BLACK

def pattern_text(l, m, r):
    # az 3 javab-e True/False yek olgu-ye sade misazad: # yani khat, . yani zamin
    text = ""
    for sees in [l, m, r]:
        if sees:
            text = text + "#"
        else:
            text = text + "."
    return text

while True:
    l = is_black(s_left.value())
    m = is_black(s_mid.value())
    r = is_black(s_right.value())
    print(pattern_text(l, m, r))
    time.sleep(0.2)
