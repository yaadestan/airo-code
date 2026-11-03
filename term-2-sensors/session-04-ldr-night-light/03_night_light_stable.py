# Term 2 - Session 04 - cheragh khab payedar ba do astane va moteghayere state
from machine import Pin, ADC
import time

ldr = ADC(Pin(35))
ldr.atten(ADC.ATTN_11DB)

led = Pin(25, Pin.OUT)

# do astane ba "fasele amniat" beyneshan (hysteresis)
DARK_LIMIT = 1600   # paeen-tar az in -> hatman tarik ast
LIGHT_LIMIT = 2000  # bala-tar az in -> hatman roshan ast

lamp_on = 0  # moteghayere state: 0 yani cheragh khamush

while True:
    value = ldr.read()
    if value < DARK_LIMIT:
        lamp_on = 1
    if value > LIGHT_LIMIT:
        lamp_on = 0
    led.value(lamp_on)
    print("Light:", value, " Lamp:", lamp_on)
    time.sleep_ms(200)
