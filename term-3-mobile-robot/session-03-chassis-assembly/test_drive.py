# test_drive.py — jalase 3 term 3
# avalin harekat-e robot! aval rooye paye, bad rooye zamin.

import time
import robot

print("test dar 3 sanie shoroo mishavad...")
time.sleep(3)

print("jelo")
robot.forward(800)
time.sleep(2)
robot.stop()
time.sleep(1)

print("aghab")
robot.backward(800)
time.sleep(2)
robot.stop()
time.sleep(1)

print("gardesh be rast")
robot.turn_right(700)
time.sleep(1)
robot.stop()
time.sleep(1)

print("gardesh be chap")
robot.turn_left(700)
time.sleep(1)
robot.stop()

print("tamam shod!")
