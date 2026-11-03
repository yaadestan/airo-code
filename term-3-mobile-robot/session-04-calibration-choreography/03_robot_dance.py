# Term 3 - Session 04 - raghs-e robot: list-e harekat-ha + for + if/elif
import robot
import time

SPEED = 700
TURN_90 = 0.45   # haman adad-e calibre-shode-ye robot-e khodet

# harekat-haye raghs: har ozv-e list yek ghadam ast
dance = ["jelo", "rast", "jelo", "chap", "aghab", "charkh", "jelo"]

for move in dance:
    print(f"harekat: {move}")
    if move == "jelo":
        robot.forward_time(SPEED, 1.0)
    elif move == "aghab":
        robot.backward_time(SPEED, 1.0)
    elif move == "rast":
        robot.turn_right_time(SPEED, TURN_90)
    elif move == "chap":
        robot.turn_left_time(SPEED, TURN_90)
    elif move == "charkh":
        robot.turn_right_time(SPEED, TURN_90 * 4)   # yek dor-e kamel: 4 x 90 daraje
    time.sleep(0.3)   # yek nafas beyn-e harekat-ha

print("raghs tamam shod!")
