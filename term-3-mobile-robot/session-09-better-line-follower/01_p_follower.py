# Term 3 - Session 09 - donbal-konande-ye khat ba control-e P
# formul: diff = KP * error | chap = BASE + diff | rast = BASE - diff
# robot.py-ye JADID (ba tank va clamp) bayad rooye board bashad!
from machine import Pin
import robot
import time

s_left = Pin(34, Pin.IN)
s_mid = Pin(35, Pin.IN)
s_right = Pin(36, Pin.IN)

BLACK = 1        # kalibrasion-e jalase 7: agar module-at barax bud 0 kon
BASE = 550       # sorat-e paye-ye har do charkh
KP = 60          # zarib-e P - ba azmayesh baraye robot-e KHODET tanzim kon!
LOST = 99        # code-e makhsoos: khat gom shod (mesl-e -1 baraye HC-SR04)

def read_error():
    # khat kojast? manfi = samt-e chap, 0 = markaz, mosbat = samt-e rast
    l = s_left.value() == BLACK
    m = s_mid.value() == BLACK
    r = s_right.value() == BLACK
    if l and m:
        return -1    # kami chap
    if r and m:
        return 1     # kami rast
    if l:
        return -2    # kamelan chap
    if r:
        return 2     # kamelan rast
    if m:
        return 0     # daghighan markaz
    return LOST      # hich sensori khat ra nemibinad

while True:
    error = read_error()
    if error == LOST:
        robot.stop()
    else:
        diff = KP * error
        robot.tank(BASE + diff, BASE - diff)
    time.sleep(0.02)
