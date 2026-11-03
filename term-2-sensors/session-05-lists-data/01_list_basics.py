# Term 2 - Session 05 - ashnayi ba list: sakhtan, index, append, pop
# in file hardware nemikhad - faghat Run kon va khoruji ra bekhan

scores = [12, 15, 9]
print("List:", scores)
print("Tedade ozv-ha:", len(scores))

# index az 0 shoru mishavad!
print("Ozve aval:", scores[0])
print("Ozve akhar:", scores[2])

# avaz kardane yek ozv ba index
scores[1] = 20
print("Bad az taghir:", scores)

# append: ezafe kardan be akhare list
scores.append(18)
print("Bad az append:", scores)
print("Tedade jadid:", len(scores))

# liste khali ke kam-kam bozorg mishavad
readings = []
for i in range(5):
    readings.append(i * 10)
print("Liste sakhte-shode ba halghe:", readings)

# pop(0): bardashtane ozve aval
first = readings.pop(0)
print("Ozve bardashte-shode:", first)
print("Bad az pop(0):", readings)

# halghe ruye list (mesle melody terme 1)
for x in scores:
    print("Nomre:", x)
