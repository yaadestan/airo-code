# Term 3 - Session 06 - hamoon raftar, in bar ba mashin-e halat (state machine)
from machine import Pin
import machine
import robot
import time

trig = Pin(5, Pin.OUT)
echo = Pin(18, Pin.IN)

SPEED = 650
SAFE_CM = 25
TURN_90 = 0.45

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

state = "FORWARD"   # halat-e shoroo: boro jelo

while True:
    d = read_distance_cm()

    if state == "FORWARD":
        robot.forward(SPEED)
        if d >= 0 and d < SAFE_CM:
            robot.stop()
            print(f"mane dar {d} cm -> BACK")
            state = "BACK"

    elif state == "BACK":
        robot.backward_time(SPEED, 0.4)
        print("-> TURN")
        state = "TURN"

    elif state == "TURN":
        robot.turn_right_time(SPEED, TURN_90)
        print("-> FORWARD")
        state = "FORWARD"

    time.sleep(0.05)
