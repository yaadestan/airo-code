# Term 2 - Session 10 - Stage B: se safhe rooye OLED + dokme baraye avaz kardan
# Istgah havashenasi roomizi - ghadam e dovom

from machine import Pin, ADC, I2C
import ssd1306
import dht
import time

# ---------- pich-haye tanzim (constants) ----------
DHT_EVERY = 20      # har 20 dor e halghe (~2 sanie) yek bar DHT bekhan
LIGHT_SAMPLES = 5   # tedad nemune baraye miangin e noor (dars 5)

# ---------- sakht-afzar ----------
sensor = dht.DHT11(Pin(16))
ldr = ADC(Pin(35))
ldr.atten(ADC.ATTN_11DB)
button1 = Pin(32, Pin.IN, Pin.PULL_UP)  # feshorde = 0 (term 1)
i2c = I2C(0, scl=Pin(22), sda=Pin(21))
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

# ---------- tabe-ha ----------
def map_value(x, in_min, in_max, out_min, out_max):
    # tabdil adad az yek baze be baze dige
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def read_light_avg():
    # 5 nemune az LDR + miangin (dars 5) -> adad e aroom tar
    readings = []
    for i in range(LIGHT_SAMPLES):
        readings.append(ldr.read())
        time.sleep_ms(10)
    total = 0
    for r in readings:
        total = total + r
    return total // len(readings)  # taghsim e sahih -> adad e sahih


def show_screen(screen, t, h, light):
    # hame ye naghashi e safhe yek ja: aval fill(0), akharesh show()
    oled.fill(0)
    if screen == 0:
        oled.text("== WEATHER ==", 0, 0)
        oled.text(f"TEMP: {t} C", 0, 20)
        oled.text(f"HUM:  {h} %", 0, 32)
    elif screen == 1:
        oled.text("== LIGHT ==", 0, 0)
        oled.text(f"RAW: {light}", 0, 20)
        bar = map_value(light, 0, 4095, 0, 128)
        oled.fill_rect(0, 34, bar, 10, 1)
    else:
        oled.text("== ABOUT ==", 0, 0)
        oled.text("Weather Station", 0, 20)
        oled.text("Term 2 Project", 0, 32)
    oled.show()


# ---------- halghe asli ----------
screen = 0
t = 0
h = 0
light = 0
timer = 0  # shomarande ye makoos: 0 yani vaghte khandan e sensor

while True:
    if timer <= 0:
        try:
            sensor.measure()
            t = sensor.temperature()
            h = sensor.humidity()
        except OSError:
            print("Khata dar khandan DHT! sim-keshi ra check kon")
        light = read_light_avg()
        timer = DHT_EVERY
    if button1.value() == 0:
        screen = screen + 1
        if screen > 2:
            screen = 0  # bargasht be safhe ye aval
        time.sleep_ms(200)  # debounce (term 1)
    show_screen(screen, t, h, light)
    timer = timer - 1
    time.sleep_ms(100)
