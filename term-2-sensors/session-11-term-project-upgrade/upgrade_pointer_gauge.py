# Term 2 - Session 11 - Upgrade 3: aghrabe ye dama rooye safhe ye kaghazi
# Servo be jaye parcham e 3 halate, mesl e yek gauge kar mikonad (dars 3 + dars 8)
# Safhe ye kaghazi nim-dayere: 0 daraje C dar chap (zavie 170), 40 dar rast (zavie 10)

from machine import Pin, ADC, I2C, PWM
import ssd1306
import dht
import time

# ---------- pich-haye tanzim (constants) ----------
ALERT_TEMP = 32     # az in dama be bala: boogh e hoshdar + ALERT rooye safhe
DHT_EVERY = 20      # har 20 dor e halghe (~2 sanie) yek bar DHT bekhan
LIGHT_SAMPLES = 5   # tedad nemune baraye miangin e noor (dars 5)
GAUGE_MIN_T = 0     # avale safhe ye kaghazi (daraje C)
GAUGE_MAX_T = 40    # akhare safhe ye kaghazi (daraje C)
ANGLE_LEFT = 170    # zavie ye servo baraye GAUGE_MIN_T
ANGLE_RIGHT = 10    # zavie ye servo baraye GAUGE_MAX_T

# ---------- sakht-afzar ----------
sensor = dht.DHT11(Pin(16))
ldr = ADC(Pin(35))
ldr.atten(ADC.ATTN_11DB)
button1 = Pin(32, Pin.IN, Pin.PULL_UP)  # feshorde = 0 (term 1)
buzzer = PWM(Pin(4))
buzzer.duty(0)  # avale kar saket bash (mesl e dars 6)
servo = PWM(Pin(13), freq=50)  # servo hatman freq=50 (dars 8)
i2c = I2C(0, scl=Pin(22), sda=Pin(21))
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

# ---------- tabe-ha ----------
def map_value(x, in_min, in_max, out_min, out_max):
    # tabdil adad az yek baze be baze dige
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def set_angle(deg):
    # 0 ta 180 daraje -> duty 26 ta 123 (0.5ms ta 2.4ms az 20ms)
    duty = int(26 + (deg / 180) * 97)
    servo.duty(duty)


def beep(freq_hz, duration_ms):
    # yek boogh e kutah ba buzzer (term 1)
    buzzer.freq(freq_hz)
    buzzer.duty(512)
    time.sleep_ms(duration_ms)
    buzzer.duty(0)


def double_beep():
    # do boogh e poshte ham baraye hoshdar (hamun 880 e dars 6)
    beep(880, 80)
    time.sleep_ms(80)
    beep(880, 80)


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


def temp_to_angle(temp):
    # dama -> zavie ye aghrabe. map e barax: dama bala miravad, zavie kam mishavad
    # aval dama ra dar baze ye safhe ghichi kon ke aghrabe az safhe birun nazanad
    if temp < GAUGE_MIN_T:
        temp = GAUGE_MIN_T
    if temp > GAUGE_MAX_T:
        temp = GAUGE_MAX_T
    return map_value(temp, GAUGE_MIN_T, GAUGE_MAX_T, ANGLE_LEFT, ANGLE_RIGHT)


def show_screen(screen, t, h, light, alert):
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
        oled.text("+ Temp Gauge", 0, 32)
    if alert == 1:
        oled.text("!! ALERT !!", 20, 52)  # ghabl az show() bashad!
    oled.show()


# ---------- halghe asli ----------
screen = 0
t = 0
h = 0
light = 0
alert = 0
timer = 0  # shomarande ye makoos: 0 yani vaghte khandan e sensor

set_angle(90)  # aghrabe vasat e safhe (hodud e 20 daraje C rooye kaghaz)

while True:
    if timer <= 0:
        try:
            sensor.measure()
            t = sensor.temperature()
            h = sensor.humidity()
        except OSError:
            print("Khata dar khandan DHT! sim-keshi ra check kon")
        light = read_light_avg()
        set_angle(temp_to_angle(t))  # aghrabe be jaye parcham
        if t >= ALERT_TEMP:
            alert = 1
            double_beep()
        else:
            alert = 0
        timer = DHT_EVERY
    if button1.value() == 0:
        screen = screen + 1
        if screen > 2:
            screen = 0  # bargasht be safhe ye aval
        time.sleep_ms(200)  # debounce (term 1)
    show_screen(screen, t, h, light, alert)
    timer = timer - 1
    time.sleep_ms(100)
