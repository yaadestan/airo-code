# Term 4 - Session 01 - scan: che shabake-hayi in atraf hastand?
import network

wlan = network.WLAN(network.STA_IF)
wlan.active(True)

print("dar hale scan...")
nets = wlan.scan()
print(f"{len(nets)} shabake peyda shod:")
for net in nets:
    print(net)
