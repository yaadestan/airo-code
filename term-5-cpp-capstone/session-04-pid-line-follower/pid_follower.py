# Term 5 - Session 04 - hamun PID dar MicroPython (baraye moghayese-ye do zaban)
# mantegh khat-be-khat hamun pid_follower.ino ast
# robot.py-e term 3 jalase 9 (ba tank va clamp) bayad rooye board bashad!
from machine import Pin
import robot
import time

s_left = Pin(34, Pin.IN)
s_mid = Pin(35, Pin.IN)
s_right = Pin(36, Pin.IN)

BLACK = 1          # kalibrasion-e term 3: agar module-at barax bud 0 kon

# --- se voloom-e control (adad-haye robot-e MAN) ---
KP = 150
KD = 600
KI = 0.4
MAX_I = 150        # gire-ye kise-ye integral (zedd-e windup)

BASE = 550         # sorat-e paye (0 ta 1023)
SEARCH_SPEED = 450
LOOP_MS = 10       # zarban-e hadaf: 100 bar dar sanie


def error_from(l, m, r):
    # hamun jadval-e term 3 jalase 9: manfi = chap, mosbat = rast
    if l and m:
        return -1
    if r and m:
        return 1
    if l:
        return -2
    if r:
        return 2
    return 0


def clamp(value, low, high):
    if value < low:
        return low
    if value > high:
        return high
    return value


# hafeze-ye PID: beyn-e zarban-ha zende mimanad
integral = 0
last_error = 0
running = True

# dashboard
loop_count = 0
last_report = time.ticks_ms()

while running:
    l = s_left.value() == BLACK
    m = s_mid.value() == BLACK
    r = s_right.value() == BLACK

    if l and m and r:
        # navar-e arzi-ye payan: halat-e khas avval!
        robot.stop()
        print("payan-e khat! zaman ra sabt kon.")
        running = False
    elif not l and not m and not r:
        # khat gom shod: kise-ye integral ra khali kon va donbalash begard
        integral = 0
        if last_error > 0:
            robot.turn_right(SEARCH_SPEED)
        else:
            robot.turn_left(SEARCH_SPEED)
    else:
        error = error_from(l, m, r)

        # ghalb-e PID: se harf, se hokm
        integral = clamp(integral + error, -MAX_I, MAX_I)
        derivative = error - last_error
        last_error = error

        diff = KP * error + KI * integral + KD * derivative
        robot.tank(BASE + diff, BASE - diff)

    # dashboard: har sanie yek gozaresh
    loop_count = loop_count + 1
    if time.ticks_diff(time.ticks_ms(), last_report) >= 1000:
        print("loop dar sanie:", loop_count)
        loop_count = 0
        last_report = time.ticks_ms()

    time.sleep_ms(LOOP_MS)

print("barname tamam shod.")
