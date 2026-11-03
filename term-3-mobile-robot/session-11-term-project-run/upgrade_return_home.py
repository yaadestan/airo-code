# Term 3 - Session 11 - Upgrade: mamooriat-e raft-o-bargasht (bargasht be khane)
# payane -> raghs -> 180 daraje -> az navar rad sho -> khat ra bargard -> khane
# zamin: YEK navar-e arzi-ye dovom dar manteghe-ye shoroo bechasban!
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

def victory_dance():
    # raghs-e piroozi (jalase 4)
    time.sleep(0.5)
    robot.turn_left_time(600, 0.15)
    robot.turn_right_time(600, 0.3)
    robot.turn_left_time(600, 0.15)

# ---------- shomaresh-e makoos-e shoroo ----------
print("robot ra dar manteghe-ye shoroo bogzar va dastat ra bekesh kenar...")
for n in range(5, 0, -1):
    print(n)
    time.sleep(1)
print("GO!")

# ---------- mashin-e halat + motaghayer-e vaziat-e bargasht ----------
running = True
state = "FOLLOW"
obstacles = 0    # shomarande: chand mane door zadim (raft + bargasht)?
going_home = 0   # 0 = masir-e raft, 1 = masir-e bargasht (term 1: state!)

while running:
    if state == "FOLLOW":
        d = read_distance_cm()
        if d >= 0 and d < SAFE_CM:
            print(f"mane dar {d} cm -> AVOID")
            state = "AVOID"
        else:
            l = s_left.value() == BLACK
            m = s_mid.value() == BLACK
            r = s_right.value() == BLACK
            if l and m and r:
                state = "FINISH"
            elif l:
                robot.turn_left(TURN_SPEED)
            elif r:
                robot.turn_right(TURN_SPEED)
            elif m:
                robot.forward(SPEED)
            else:
                robot.stop()

    elif state == "AVOID":
        ok = bypass_obstacle()
        if ok == 1:
            obstacles = obstacles + 1
            state = "FOLLOW"
        else:
            print("mamooriat natamam: khat gom shod")
            running = False

    elif state == "FINISH":
        robot.stop()
        if going_home == 0:
            print("payane! tahvil anjam shod - hala bargard khane")
            victory_dance()
            robot.turn_right_time(TURN_SPEED, TURN_90 * 2)   # 180 daraje (jalase 6)
            robot.forward_time(SPEED, 0.5)   # KOOR az navar rad sho (bug-e jashn-e zoodras!)
            going_home = 1
            state = "FOLLOW"
        else:
            print(f"be KHANE residim! gozaresh: {obstacles} mane dar kol-e safar")
            victory_dance()
            running = False

    time.sleep(0.02)
