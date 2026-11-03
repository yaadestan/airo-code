# Term 2 - Session 05 - gozareshgare noor: min/max/miangin ba LDR
from machine import Pin, ADC
import time

ldr = ADC(Pin(35))
ldr.atten(ADC.ATTN_11DB)

while True:
    # har dor: 10 gheraate taze jam kon
    readings = []
    for i in range(10):
        readings.append(ldr.read())
        time.sleep_ms(200)

    # min va max ra dasti peyda kon
    lowest = readings[0]   # shoru ba ozve aval, na ba 0!
    highest = readings[0]
    total = 0
    for x in readings:
        if x < lowest:
            lowest = x
        if x > highest:
            highest = x
        total = total + x

    avg = total / len(readings)
    print("---- Gozareshe 10 gheraat ----")
    print(f"MIN: {lowest}   MAX: {highest}   AVG: {avg}")
