# Term 3 - Session 04 - masir-e morabbai: 4 zel + 4 charkhesh-e 90 daraje
import robot

SPEED = 700        # sorat-e harekat (duty az 0 ta 1023)
SIDE_TIME = 1.5    # zaman-e har zel (sanie)
TURN_90 = 0.45     # zaman-e charkhesh-e 90 daraje - ba azmayesh tanzim kon!

for i in range(4):
    print(f"zel-e {i}")
    robot.forward_time(SPEED, SIDE_TIME)
    robot.turn_right_time(SPEED, TURN_90)

print("morabba tamam shod!")
