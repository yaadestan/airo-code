# Term 2 - Session 04 - cheragh khab sade ba yek astane (threshold)
from machine import Pin, ADC
import time

ldr = ADC(Pin(35))
ldr.atten(ADC.ATTN_11DB)

led = Pin(25, Pin.OUT)

# in adad ra az calibration otagh khodet peyda kon:
# vasat-e adad-e roshan va adad-e tarik
THRESHOLD = 1800

while True:
    value = ldr.read()
    if value < THRESHOLD:
        led.value(1)  # tarik ast -> cheragh roshan
    else:
        led.value(0)  # roshan ast -> cheragh khamush
    print("Light:", value)
    time.sleep_ms(200)
