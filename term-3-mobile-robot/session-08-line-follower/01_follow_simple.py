# Term 3 - Session 08 - donbal-konande-ye khat - mantegh-e on-off ba 3 sensor
# sensor-ha: chap=34, vasat=35, rast=36 | robot.py-ye jalase 4 rooye board bashad
from machine import Pin
import robot
import time

s_left = Pin(34, Pin.IN)
s_mid = Pin(35, Pin.IN)
s_right = Pin(36, Pin.IN)

BLACK = 1        # kalibrasion-e jalase 7: agar module-at barax bud 0 kon
SPEED = 500      # sorat-e mostaghim: aheste shoroo kon!
TURN_SPEED = 600 # sorat-e charkhesh

while True:
    l = s_left.value() == BLACK
    m = s_mid.value() == BLACK
    r = s_right.value() == BLACK

    if l:
        robot.turn_left(TURN_SPEED)    # khat raft chap -> bepich chap
    elif r:
        robot.turn_right(TURN_SPEED)   # khat raft rast -> bepich rast
    elif m:
        robot.forward(SPEED)           # khat zir-e cheshm-e vasat -> mostaghim
    else:
        robot.stop()                   # hich kas khat ra nemibinad -> bayst
    time.sleep(0.02)                   # 50 tasmim dar sanie!
