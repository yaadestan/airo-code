# robot.py - Term 3 - Session 04 (+ clamp va tank dar jalase 9)
# module-e harekat-e robot + zarib-e tashih (calibration) + harekat-e zaman-bandi-shode
# L298N: ENA=32, IN1=26, IN2=27, IN3=14, IN4=25, ENB=33
# Motor-e chap: ENA + IN1/IN2   |   Motor-e rast: ENB + IN3/IN4

from machine import Pin, PWM
import time

ena = PWM(Pin(32), freq=1000)   # sorat-e motor-e chap
in1 = Pin(26, Pin.OUT)
in2 = Pin(27, Pin.OUT)
in3 = Pin(14, Pin.OUT)
in4 = Pin(25, Pin.OUT)
enb = PWM(Pin(33), freq=1000)   # sorat-e motor-e rast

# zarib-e tashih: motor-e tondtar ra kami aheste mikonim ta robot saf beravad
# in do adad ra ba "test-e khat-e rast" baraye robot-e KHODET tanzim kon
FACTOR_LEFT = 0.94
FACTOR_RIGHT = 1.0

def set_speed(speed):
    # duty faghat adad-e sahih ghabul mikonad -> int() lazem ast
    ena.duty(int(speed * FACTOR_LEFT))
    enb.duty(int(speed * FACTOR_RIGHT))

def forward(speed):
    in1.value(1)
    in2.value(0)
    in3.value(1)
    in4.value(0)
    set_speed(speed)

def backward(speed):
    in1.value(0)
    in2.value(1)
    in3.value(0)
    in4.value(1)
    set_speed(speed)

def turn_left(speed):
    # chap aghab, rast jelo -> charkhesh dar ja be samt-e chap
    in1.value(0)
    in2.value(1)
    in3.value(1)
    in4.value(0)
    set_speed(speed)

def turn_right(speed):
    # chap jelo, rast aghab -> charkhesh dar ja be samt-e rast
    in1.value(1)
    in2.value(0)
    in3.value(0)
    in4.value(1)
    set_speed(speed)

def stop():
    set_speed(0)
    in1.value(0)
    in2.value(0)
    in3.value(0)
    in4.value(0)

# --- harekat-haye zaman-bandi-shode (jadid dar jalase 4) ---

def forward_time(speed, seconds):
    forward(speed)
    time.sleep(seconds)
    stop()

def backward_time(speed, seconds):
    backward(speed)
    time.sleep(seconds)
    stop()

def turn_left_time(speed, seconds):
    turn_left(speed)
    time.sleep(seconds)
    stop()

def turn_right_time(speed, seconds):
    turn_right(speed)
    time.sleep(seconds)
    stop()

# --- jadid dar jalase 9: control-e P do sorat-e motafavet mikhahad ---

def clamp(value, low, high):
    # adad ra dar baze-ye mojaz negah midarad (duty faghat 0 ta 1023!)
    if value < low:
        return low
    if value > high:
        return high
    return value

def tank(left, right):
    # har do charkh be jelo, vali har kodam ba sorat-e khodash
    # yek taraf tondtar az digari -> robot narm va peyvaste mipichad
    in1.value(1)
    in2.value(0)
    in3.value(1)
    in4.value(0)
    ena.duty(clamp(int(left * FACTOR_LEFT), 0, 1023))
    enb.duty(clamp(int(right * FACTOR_RIGHT), 0, 1023))

stop()                 # dar shoroo hame chiz khamoosh — imeni!
