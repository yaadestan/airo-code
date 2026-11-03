# Term 3 - Session 10 - Stage A: donbal-konande-ye jalase 8 + raghs-e piroozi
# payane = navar-e arzi (###): ghanun-e tala-yi jalase 8 - halat-e khas AVAL!
from machine import Pin
import robot
import time

s_left = Pin(34, Pin.IN)    # sensor-e khat - chap (jalase 7)
s_mid = Pin(35, Pin.IN)     # sensor-e khat - vasat
s_right = Pin(36, Pin.IN)   # sensor-e khat - rast

BLACK = 1          # kalibrasion-e jalase 7: agar module-at barax bud 0 kon
SPEED = 500        # sorat rooye khat (masir-e ghos-dar -> aramtar)
TURN_SPEED = 600   # sorat-e charkhesh baraye bargasht be khat

running = True

while running:
    l = s_left.value() == BLACK
    m = s_mid.value() == BLACK
    r = s_right.value() == BLACK

    if l and m and r:
        # emzaye payane: shart-e khas GHABL az shart-haye omumi (jalase 8)
        robot.stop()
        print("FINISH! be payane residim")
        running = False
    elif l:
        robot.turn_left(TURN_SPEED)
    elif r:
        robot.turn_right(TURN_SPEED)
    elif m:
        robot.forward(SPEED)
    else:
        robot.stop()   # hich sensori khat nemibinad (jalase 8)
    time.sleep(0.02)

# raghs-e piroozi - hamun harekat-haye zaman-bandi-shode-ye jalase 4!
time.sleep(0.5)
robot.turn_left_time(600, 0.15)
robot.turn_right_time(600, 0.3)
robot.turn_left_time(600, 0.15)
print("Stage A pass shod: khat + payane")
