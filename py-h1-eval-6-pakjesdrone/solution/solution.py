import math

x1 = int(input("x depot: "))
y1 = int(input("y depot: "))
x2 = int(input("x klant: "))
y2 = int(input("y klant: "))
snelheid = float(input("Snelheid: "))
afstand = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
seconden = math.ceil(afstand / snelheid)
batterij = 100 - seconden * 0.4
print("Afstand:", round(afstand, 2), "m")
print("Vliegtijd:", seconden // 60, "min", seconden % 60, "s")
print("Batterij over:", round(batterij, 1), "%")
