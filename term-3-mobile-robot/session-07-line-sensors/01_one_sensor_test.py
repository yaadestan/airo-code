# Term 3 - Session 07 - test-e yek sensor-e khat (TCRT5000)
# D0-e sensor-e vasat -> GPIO 35 (pin-haye 34/35/36 faghat-vorudi hastand)
from machine import Pin
import time

s_mid = Pin(35, Pin.IN)

while True:
    print(f"sensor-e vasat: {s_mid.value()}")
    time.sleep(0.2)
