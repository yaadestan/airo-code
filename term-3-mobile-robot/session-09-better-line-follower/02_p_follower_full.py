# Term 3 - Session 09 - noskhe-ye kamel: control-e P + payan-e khat + jostojoo
# agar khat gom shod: be samt-e akharin error becharkh ta peydayash koni
from machine import Pin
import robot
import time

s_left = Pin(34, Pin.IN)
s_mid = Pin(35, Pin.IN)
s_right = Pin(36, Pin.IN)

BLACK = 1
BASE = 550
KP = 60
SEARCH_SPEED = 450   # sorat-e charkhesh hangam-e jostojoo-ye khat

def error_from(l, m, r):
    # faghat vaghti seda mishavad ke hadeaghal yek sensor khat ra mibinad
    if l and m:
        return -1
    if r and m:
        return 1
    if l:
        return -2
    if r:
        return 2
    return 0    # faghat vasat

last_error = 0   # akharin ja-yi ke khat dide shod - baraye jostojoo
running = True

while running:
    l = s_left.value() == BLACK
    m = s_mid.value() == BLACK
    r = s_right.value() == BLACK

    if l and m and r:
        # navar-e arzi-ye payan (jalase 8): halat-e khas avval!
        robot.stop()
        print("payan-e khat! zaman ra sabt kon.")
        running = False
    elif not l and not m and not r:
        # khat gom shod: be samti bepich ke akharin bar khat anja bud
        if last_error > 0:
            robot.turn_right(SEARCH_SPEED)
        else:
            robot.turn_left(SEARCH_SPEED)
    else:
        error = error_from(l, m, r)
        last_error = error
        diff = KP * error
        robot.tank(BASE + diff, BASE - diff)
    time.sleep(0.02)

print("barname tamam shod.")
