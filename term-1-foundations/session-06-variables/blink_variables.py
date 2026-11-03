# blink_variables.py
# cheshmak ba variable: yek adad ra avaz kon,
# hame-ye cheshmak-ha ba ham avaz mishavand!
# madar haman madar-e jalase 5 ast: GPIO25 -> 220 ohm -> LED -> GND
# hanuz bedune halghe -- halghe ra jalase 7 yad migirim.

import machine
import time

# led ham yek variable ast: dastgireh-ye control-e paye 25
led = machine.Pin(25, machine.Pin.OUT)

# hafeze-ye barname: zaman-e roshan va khamush (sanie, float)
on_time = 0.2
off_time = 0.2

print(f"cheshmak ba {on_time} sanie")

# --- cheshmak 1 ---
led.value(1)
time.sleep(on_time)
led.value(0)
time.sleep(off_time)

# --- cheshmak 2 ---
led.value(1)
time.sleep(on_time)
led.value(0)
time.sleep(off_time)

# --- cheshmak 3 ---
led.value(1)
time.sleep(on_time)
led.value(0)
time.sleep(off_time)

print("tamam shod!")
