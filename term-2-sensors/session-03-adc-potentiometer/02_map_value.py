# Term 2 - Session 03 - tabe map_value: tarjome-ye baze be baze

def map_value(x, in_min, in_max, out_min, out_max):
    # tabdil adad az yek baze be baze dige
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min

# test-ha: javab-e dorost ra kenar-e har khat neveshtim
print(map_value(0, 0, 4095, 0, 1023))       # bayad 0 shavad
print(map_value(4095, 0, 4095, 0, 1023))    # bayad 1023 shavad
print(map_value(2048, 0, 4095, 0, 1023))    # bayad hodud-e 511 shavad
print(map_value(0, 0, 4095, 200, 2000))     # bayad 200 shavad (kaf-e baze-ye jadid)
print(map_value(4095, 0, 4095, 200, 2000))  # bayad 2000 shavad
print(map_value(1000, 0, 4095, 200, 2000))  # bayad hodud-e 639 shavad
