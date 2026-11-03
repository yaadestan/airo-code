# Term 3 - Session 10 - Stage B: khat + door zadan-e mane (manovr-e jabe-i)
# HC-SR04 jelo-ye robot (jalase 5) + harekat-haye zaman-bandi-shode (jalase 4)
from machine import Pin
import machine
import robot
import time

s_left = Pin(34, Pin.IN)    # sensor-e khat - chap
s_mid = Pin(35, Pin.IN)     # sensor-e khat - vasat
s_right = Pin(36, Pin.IN)   # sensor-e khat - rast
trig = Pin(5, Pin.OUT)
echo = Pin(18, Pin.IN)

# ---------- pich-haye tanzim ----------
BLACK = 1          # kalibrasion-e jalase 7
SPEED = 500        # sorat rooye khat
TURN_SPEED = 600   # sorat-e charkhesh
TURN_90 = 0.45     # zaman-e charkhesh-e 90 daraje-ye robot-e KHODET (jalase 4)
SAFE_CM = 20       # mane nazdiktar az in -> manovr
SIDE_TIME = 0.8    # zaman-e kenar raftan az khat
PASS_TIME = 1.2    # zaman-e rad shodan az kenar-e mane
LOST_LIMIT = 300   # timeout-e peyda kardan-e khat (~3 sanie, jalase 6)

def read_distance_cm():
    trig.value(0)
    time.sleep_us(2)
    trig.value(1)
    time.sleep_us(10)
    trig.value(0)
    t = machine.time_pulse_us(echo, 1, 30000)
    if t < 0:
        return -1
    return t // 58

def line_seen():
    # aya alan hade-aghal yek sensor khat ra mibinad? (1 = bale, 0 = na)
    l = s_left.value() == BLACK
    m = s_mid.value() == BLACK
    r = s_right.value() == BLACK
    if l or m or r:
        return 1
    return 0

def bypass_obstacle():
    # manovr-e jabe-i: az samt-e chap door bezan va be khat bargard
    # 1 barmigardanad agar be khat residim, 0 agar gom shodim
    robot.stop()
    time.sleep(0.3)
    robot.turn_left_time(TURN_SPEED, TURN_90)    # 1) roo be chap
    robot.forward_time(SPEED, SIDE_TIME)         # 2) az khat kenar boro
    robot.turn_right_time(TURN_SPEED, TURN_90)   # 3) dobare roo be jelo
    robot.forward_time(SPEED, PASS_TIME)         # 4) az kenar-e mane rad sho
    robot.turn_right_time(TURN_SPEED, TURN_90)   # 5) roo be khat
    count = 0
    robot.forward(SPEED)                         # 6) boro ta khat ra bebini
    while line_seen() == 0:
        count = count + 1
        if count > LOST_LIMIT:
            robot.stop()
            print("khat peyda nashod! adad-haye manovr ra tanzim kon")
            return 0
        time.sleep(0.01)
    robot.forward_time(SPEED, 0.15)              # 7) kami jelotar, ta vasat-e khat
    robot.turn_left_time(TURN_SPEED, TURN_90)    # 8) dobare ham-jahat-e masir
    print("be khat bargashtim!")
    return 1

running = True

while running:
    d = read_distance_cm()
    if d >= 0 and d < SAFE_CM:
        print(f"mane dar {d} cm -> manovr-e jabe-i")
        ok = bypass_obstacle()
        if ok == 0:
            running = False   # gom shodim -> tavaghof-e amn

    l = s_left.value() == BLACK
    m = s_mid.value() == BLACK
    r = s_right.value() == BLACK

    if l and m and r:
        # emzaye payane: shart-e khas aval! (ghanun-e tala-yi jalase 8)
        robot.stop()
        print("FINISH! Stage B kamel shod")
        running = False
    elif l:
        robot.turn_left(TURN_SPEED)
    elif r:
        robot.turn_right(TURN_SPEED)
    elif m:
        robot.forward(SPEED)
    else:
        robot.stop()
    time.sleep(0.02)
