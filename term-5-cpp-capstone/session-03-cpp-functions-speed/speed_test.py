# Term 5 - Session 03 - mosabeghe-ye sorat: davande-ye MicroPython
import time

count = 0
start = time.ticks_ms()      # kornometr ra bezan!
while time.ticks_diff(time.ticks_ms(), start) < 1000:
    count = count + 1        # yek dor-e dige

print(f"MicroPython: {count} dor dar 1 sanie")
