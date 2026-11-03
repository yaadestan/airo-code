# Term 2 - Session 01 - return: tabe-i ke javab pas midahad

def c_to_f(c):
    # dama-ye Celsius ra be Fahrenheit tabdil mikonad
    return c * 1.8 + 32

def add(a, b):
    # jam-e do adad, faghat baraye tamrin-e return
    return a + b

# return be tanhayi chizi chap nemikonad!
c_to_f(25)   # in khat ejra mishavad vali hich chizi ruye safhe nemi-ayad

# baraye tahvil gereftan-e javab: motghayer ya print
f = c_to_f(25)
print("25 daraje Celsius =", f, "Fahrenheit")
print(f"40 daraje Celsius = {c_to_f(40)} Fahrenheit")
print("2 + 3 =", add(2, 3))

# dar REPL khodet emtehan kon:
# >>> c_to_f(100)
# 212.0
# REPL javab ra az sar-e mehrabani neshan midahad,
# vali dakhel-e barname faghat print ya motghayer!
