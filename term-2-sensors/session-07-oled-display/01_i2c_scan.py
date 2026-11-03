# Term 2 - Session 07 - I2C scan: peyda kardan address OLED
from machine import Pin, I2C

# I2C shomare 0 ba pin-haye standard dore: SCL=22, SDA=21
i2c = I2C(0, scl=Pin(22), sda=Pin(21))

devices = i2c.scan()
print("Dastgah-haye rooye jadde I2C:", devices)

if len(devices) == 0:
    print("Hich dastgahi peyda nashod! SDA/SCL va taghziye ra check kon")
else:
    print("Ali! entezar dashtim [60] bebinim -> 60 haman 0x3C ast")
