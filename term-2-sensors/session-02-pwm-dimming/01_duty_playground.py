# Term 2 - Session 02 - bazi ba duty: chahar pele-ye roshanayi
from machine import Pin, PWM
import time

led = PWM(Pin(25), freq=1000)

print("duty = 0    -> kamelan khamush")
led.duty(0)
time.sleep(2)

print("duty = 100  -> noor-e kam")
led.duty(100)
time.sleep(2)

print("duty = 512  -> nesf-e roshanayi (raz-e adad-e jadooyi!)")
led.duty(512)
time.sleep(2)

print("duty = 1023 -> hamishe roshan, por-noor")
led.duty(1023)
time.sleep(2)

led.duty(0)
print("Tamam! Hala dar REPL khodet bazi kon: led.duty(300)")
