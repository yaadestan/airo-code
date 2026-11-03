# variables_repl.py
# ---------------------------------------------
# tamrin REPL -- bedune sakht-afzar!
# in khat-ha ra yeki-yeki dar Shell (jeloye >>>) type kon.
# dar REPL mitavani faghat esm-e variable ra benevisi ta
# meghdarash ra bebini; dar file bayad print konim.
# ---------------------------------------------

# 1) avalin jabe: score
score = 0
print(score)

# 2) alamat = yani "BEGOZAR", na mosavi-e riazi!
#    aval samte rast hesab mishavad, bad dar jabe gozashte mishavad:
score = score + 10
print(score)

# 3) trace ghadam be ghadam:
x = 1
x = x + 1
print(x)

# 4) esm dar barabar-e meghdar: COPY mishavad, na ettesal-e zende:
a = 5
b = a
a = 100
print(a)
print(b)

# 5) se noe dade: int, float, str
print(7)
print(7.5)
print("7")

# 6) in khat error midahad -- azash natars, emtehan kon:
# print("salam " + 5)
# TypeError: can't convert 'int' object to str implicitly

# 7) rah-e hall-e ghashang: f-string
print(f"emtiyaz: {score}")

# 8) chahar amalgar-e hesabi:
print(8 + 3)
print(8 - 3)
print(8 * 3)
print(8 / 2)
