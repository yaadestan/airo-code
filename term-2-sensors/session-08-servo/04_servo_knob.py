# Term 2 - Session 08 - farman servo ba potentiometer: avalin farman zende
from machine import Pin, PWM, ADC
import time

servo = PWM(Pin(13), freq=50)

pot = ADC(Pin(34))
pot.atten(ADC.ATTN_11DB)  # bedune in, faghat ta hodud 1 volt mikhanad

def map_value(x, in_min, in_max, out_min, out_max):
    # tabdil adad az yek baze be baze dige
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min

def set_angle(deg):
    # 0 ta 180 daraje -> duty 26 ta 123 (0.5ms ta 2.4ms az 20ms)
    duty = int(26 + (deg / 180) * 97)
    servo.duty(duty)

while True:
    raw = pot.read()  # 0 ta 4095
    deg = map_value(raw, 0, 4095, 5, 175)  # baze amn baraye servo
    set_angle(deg)
    print(f"raw: {raw}  ->  zavie: {deg}")
    time.sleep_ms(30)
