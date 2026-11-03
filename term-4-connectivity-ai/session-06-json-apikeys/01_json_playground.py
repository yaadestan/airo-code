# Term 4 - Session 06 - zamin-e bazi: dictionary-e kamel + module-ye json
import json

# --- 1) sakht-e dictionary: shenasname-ye robot-e ma ---
me = {"name": "AIRO", "speed": 600, "online": True}
print(me["name"])            # khandan ba kelid
me["speed"] = 650            # avaz kardan-e meghdar
me["color"] = "abi"          # keshoo-ye jadid ba yek khat
print(me)

# --- 2) dumps: dictionary -> reshte-ye JSON (baraye ferestadan) ---
text = json.dumps(me)
print(text)                  # deghat: quote-ha double shodand, True shod true!

# --- 3) loads: reshte-ye JSON -> dictionary (baraye fahmidan) ---
data = json.loads('{"temp": 24, "hum": 41}')
print(data["temp"] + 1)      # alan adad-e zende ast: 25

# --- 4) sakhtar-e tu-dar-tu: dictionary dar dictionary + list dar dictionary ---
robot_json = """{
  "name": "AIRO",
  "battery": {"volt": 7.4, "percent": 80},
  "sensors": ["DHT11", "LDR", "HC-SR04"]
}"""
info = json.loads(robot_json)
print(info["battery"]["percent"])   # do bar keshoo baz kon: 80
print(info["sensors"][0])           # kelid + index-e list: DHT11
