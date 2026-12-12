import math

x1 = int(input("x basis: "))
y1 = int(input("y basis: "))
x2 = int(input("x ongeval: "))
y2 = int(input("y ongeval: "))
snelheid = float(input("Snelheid: "))
afstand = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
minuten = math.ceil(afstand / snelheid * 60)
brandstof = 600 - minuten * 4.5
print("Afstand:", round(afstand, 2), "km")
print("Vliegtijd:", minuten // 60, "u", minuten % 60, "min")
print("Brandstof over:", round(brandstof, 1), "liter")
