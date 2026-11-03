# Term 3 - Session 08 - donbal-konande + tavaghof rooye navar-e payan (###)
# ghanun-e tala-yi: halat-e khas (###) GHABL az halat-haye omumi check mishavad
from machine import Pin
import robot
import time

s_left = Pin(34, Pin.IN)
s_mid = Pin(35, Pin.IN)
s_right = Pin(36, Pin.IN)

BLACK = 1
SPEED = 500
TURN_SPEED = 600

running = True

while running:
    l = s_left.value() == BLACK
    m = s_mid.value() == BLACK
    r = s_right.value() == BLACK

    if l and m and r:
        # navar-e arzi-ye payan: har 3 cheshm siyah -> istgah-e akhar!
        robot.stop()
        print("payan-e khat! be maghsad residim.")
        running = False
    elif l:
        robot.turn_left(TURN_SPEED)
    elif r:
        robot.turn_right(TURN_SPEED)
    elif m:
        robot.forward(SPEED)
    else:
        robot.stop()
        print("khat gom shod!")
    time.sleep(0.02)

print("barname tamam shod. baraye door-e badi: Run.")
