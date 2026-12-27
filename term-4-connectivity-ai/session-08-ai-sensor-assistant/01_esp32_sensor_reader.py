# Term 4 - Session 08 - gozaresh-e sensor-ha dar Shell (roye ESP32 - MicroPython!)
# medar-e term 2: DHT11 -> GPIO 16 | LDR + moghavemat 10k -> GPIO 35
from machine import Pin, ADC
import dht
import time

sensor = dht.DHT11(Pin(16))
ldr = ADC(Pin(35))
ldr.atten(ADC.ATTN_11DB)

print("gozaresh har 5 sanie - adad-ha ra baraye dastyar yaddasht kon!")
while True:
    try:
        sensor.measure()
        temp = sensor.temperature()
        hum = sensor.humidity()
        light = ldr.read() * 100 // 4095
        print(f"dama: {temp} C | rotubat: {hum} % | noor: {light} %")
    except Exception:   # OSError va ham checksum error
        print("khata-ye sensor! sim-ha ra check kon (mesle term 2)")
    time.sleep(5)
