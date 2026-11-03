# led_on.py
# roshan kardan LED ba code -- avalin farman-e sakht-afzari!
# madar: GPIO25 -> moghavemat 220 ohm -> paye boland LED -> paye kutah -> GND

import machine

# in khat be paye 25 yek esm midahad (jalase 6 kamel mifahmim yani che)
led = machine.Pin(25, machine.Pin.OUT)

# 1 yani bargh boro -> LED roshan
led.value(1)

# baraye khamush kardan, khat-e bala ra be in tabdil kon:
# led.value(0)
