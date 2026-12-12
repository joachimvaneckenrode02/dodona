import math

lengte = float(input("Lengte: "))
breedte = float(input("Breedte: "))
hoogte = float(input("Hoogte: "))
oppervlakte = 2 * (lengte + breedte) * hoogte - 3.5
liters = oppervlakte * 2 / 10
potten = math.ceil(liters / 2.5)
prijs = potten * 32.95
over = potten * 2.5 - liters
print("Te schilderen:", round(oppervlakte, 2), "m2")
print("Verf nodig:", round(liters, 2), "liter")
print("Aantal potten:", potten)
print("Prijs:", round(prijs, 2), "euro")
print("Verf over:", round(over, 2), "liter")
