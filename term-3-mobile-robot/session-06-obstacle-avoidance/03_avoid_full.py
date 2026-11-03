# Term 3 - Session 06 - robat-e doori-gozin - noskhe-ye kamel
# state machine + entekhab-e tasadofi-ye jahat (random.choice) + farar az gooshe
from machine import Pin
import machine
import robot
import random
import time

trig = Pin(5, Pin.OUT)
echo = Pin(18, Pin.IN)

SPEED = 650
SAFE_CM = 25
TURN_90 = 0.45   # zaman-e charkhesh-e 90 daraje-ye robot-e khodet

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

state = "FORWARD"
turn_count = 0    # chand mane posht-e-sar-e-ham didim?
clear_count = 0   # chand dor ast rah baz ast?

while True:
    d = read_distance_cm()

    if state == "FORWARD":
        robot.forward(SPEED)
        if d >= 0 and d < SAFE_CM:
            robot.stop()
            clear_count = 0
            print(f"mane dar {d} cm -> BACK")
            state = "BACK"
        else:
            clear_count = clear_count + 1
            if clear_count > 20:
                # ~1 sanie rah-e baz -> digar gir nistim, shomarande sefr
                turn_count = 0

    elif state == "BACK":
        robot.backward_time(SPEED, 0.4)
        state = "TURN"

    elif state == "TURN":
        direction = random.choice(["chap", "rast"])
        print(f"jahat-e tasadofi: {direction}")
        if direction == "chap":
            robot.turn_left_time(SPEED, TURN_90)
        else:
            robot.turn_right_time(SPEED, TURN_90)
        turn_count = turn_count + 1
        if turn_count >= 3:
            # 3 mane posht-e-sar-e-ham -> ehtemalan gooshe! manovr-e farar
            print("gir kardim! farar...")
            robot.backward_time(SPEED, 0.6)
            robot.turn_right_time(SPEED, TURN_90 * 2)   # taghriban 180 daraje
            turn_count = 0
        state = "FORWARD"

    time.sleep(0.05)
