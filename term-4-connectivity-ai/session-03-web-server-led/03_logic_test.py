# Term 4 - Session 03 - test-e mantegh bedune shabake (baraye Wokwi ham khub ast)
# se sefaresh-e sakhtegi be haman if-haye server midahim
from machine import Pin
import time

led = Pin(25, Pin.OUT)

fake_requests = [
    "GET /on HTTP/1.1",
    "GET /favicon.ico HTTP/1.1",
    "GET /off HTTP/1.1",
]

for request in fake_requests:
    print(f"sefaresh: {request}")
    if "GET /on" in request:
        led.value(1)
        print("  -> LED roshan shod")
    if "GET /off" in request:
        led.value(0)
        print("  -> LED khamush shod")
    time.sleep(2)
