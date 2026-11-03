# Term 2 - Session 06 - avalin khandane DHT11 (bedune try/except)
from machine import Pin
import dht

sensor = dht.DHT11(Pin(16))

sensor.measure()          # be sensor begu: alan andaze begir!
t = sensor.temperature()  # daraje selsius (adade sahih)
h = sensor.humidity()     # darsade rotubat (adade sahih)
print("Temp:", t, "C")
print("Hum:", h, "%")
