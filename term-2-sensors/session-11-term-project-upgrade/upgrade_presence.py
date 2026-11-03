# Term 2 - Session 11 - Upgrade 2: khosh-amad-goo ba HC-SR04
# Istgah e kamel + salam rooye safhe vaghti kasi be miz nazdik mishavad
# ECHO hatman ba maghsame voltage (dars 9) ya module HC-SR04P!

from machine import Pin, ADC, I2C, PWM
import machine
import ssd1306
import dht
import time

# ---------- pich-haye tanzim (constants) ----------
COLD_LIMIT = 20     # zir e in (ba margin): parcham SARD  (hamun COMFORT_MIN e dars 6)
HOT_LIMIT = 27      # balaye in (ba margin): parcham GARM (hamun COMFORT_MAX e dars 6)
MARGIN = 1          # faseleye amniat (dars 4) ke parcham naparad
ALERT_TEMP = 32     # az in dama be bala: boogh e hoshdar + ALERT rooye safhe
DHT_EVERY = 20      # har 20 dor e halghe (~2 sanie) yek bar DHT bekhan
LIGHT_SAMPLES = 5   # tedad nemune baraye miangin e noor (dars 5)
PRESENCE_CM = 50    # nazdik tar az in: salam kon
PRESENCE_FAR = 70   # door tar az in: dobare amade ye salam sho (faseleye amniat!)

# halat haye parcham (state)
COLD = 0
OK = 1
HOT = 2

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
trig = Pin(5, Pin.OUT)
echo = Pin(18, Pin.IN)  # az tarigh e maghsame voltage (dars 9)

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


def read_distance_cm():
    # tabe ye rasmi e dars 9 - kalame be kalame haman ast
    trig.value(0)
    time.sleep_us(2)
    trig.value(1)
    time.sleep_us(10)
    trig.value(0)
    t = machine.time_pulse_us(echo, 1, 30000)
    if t < 0:
        return -1  # timeout: chizi dar borde nist ya sim-keshi eshkal darad
    return t // 58


def new_flag_state(t, state):
    # parcham ba faseleye amniat: faghat ba obur e KAMEL az marz avaz mishavad
    if t <= COLD_LIMIT - MARGIN:
        state = COLD
    if t >= COLD_LIMIT + MARGIN and t <= HOT_LIMIT - MARGIN:
        state = OK
    if t >= HOT_LIMIT + MARGIN:
        state = HOT
    return state


def move_flag(state):
    # se jaygah e parcham e kaghazi rooye servo
    if state == COLD:
        set_angle(160)
    elif state == OK:
        set_angle(90)
    elif state == HOT:
        set_angle(20)


def say_hello():
    # safhe ye khosh-amad + do boogh e shad, bad 1.5 sanie mikas
    oled.fill(0)
    oled.text("*  WELCOME  *", 12, 8)
    oled.text("HELLO!", 40, 28)
    oled.text("*************", 8, 48)
    oled.show()
    beep(1200, 100)
    time.sleep_ms(100)
    beep(1800, 150)
    time.sleep_ms(1500)  # bezar salam dide shavad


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
        oled.text("+ Hello Greeter", 0, 32)
    if alert == 1:
        oled.text("!! ALERT !!", 20, 52)  # ghabl az show() bashad!
    oled.show()


# ---------- halghe asli ----------
screen = 0
flag_state = OK
t = 0
h = 0
light = 0
alert = 0
timer = 0  # shomarande ye makoos: 0 yani vaghte khandan e sensor
greeted = 0  # motaghayer e vaziat: 1 yani salam karde-am, dige tekrar nakon

set_angle(90)  # shoroo az vasat: "90 daraje, bad parcham"

while True:
    if timer <= 0:
        try:
            sensor.measure()
            t = sensor.temperature()
            h = sensor.humidity()
        except OSError:
            print("Khata dar khandan DHT! sim-keshi ra check kon")
        light = read_light_avg()
        flag_state = new_flag_state(t, flag_state)
        move_flag(flag_state)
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
    # fasele ra dar ghesmat e tond e halghe mikhanim,
    # servo faghat har 2 sanie dar block e sensor ha harekat mikonad
    d = read_distance_cm()
    if d > 0 and d < PRESENCE_CM:
        if greeted == 0:
            say_hello()
            greeted = 1
    if d > PRESENCE_FAR or d == -1:
        greeted = 0  # raft; dobare amade ye salam bash
    timer = timer - 1
    time.sleep_ms(100)
