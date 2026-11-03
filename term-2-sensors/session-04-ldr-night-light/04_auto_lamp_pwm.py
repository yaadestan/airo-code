# Term 2 - Session 04 - cheragh khodkar ba PWM: har che tarik-tar, roshan-tar
from machine import Pin, ADC, PWM
import time

ldr = ADC(Pin(35))
ldr.atten(ADC.ATTN_11DB)

lamp = PWM(Pin(25), freq=1000)
lamp.duty(0)

# adadhaye calibration otagh khodet ra begozar
DARK_VALUE = 400    # adade otaghe tarik
LIGHT_VALUE = 3200  # adade otaghe roshan

def map_value(x, in_min, in_max, out_min, out_max):
    # tabdil adad az yek baze be baze dige
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min

while True:
    value = ldr.read()
    # noor kam -> duty ziad (varune!): DARK_VALUE -> 1023, LIGHT_VALUE -> 0
    brightness = map_value(value, DARK_VALUE, LIGHT_VALUE, 1023, 0)
    # brightness ra dar baze 0 ta 1023 negah dar
    if brightness < 0:
        brightness = 0
    if brightness > 1023:
        brightness = 1023
    lamp.duty(brightness)
    print("Light:", value, " Duty:", brightness)
    time.sleep_ms(100)
