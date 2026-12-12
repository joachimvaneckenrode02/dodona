import math

lengte = float(input("Lengte woonkamer: "))
breedte = float(input("Breedte woonkamer: "))
gang = float(input("Lengte gang: "))
oppervlakte = lengte * breedte + gang * 1.2
nodig = oppervlakte * 1.08
pakken = math.ceil(nodig / 2.2)
prijs = pakken * 27.9
over = pakken * 2.2 - nodig
print("Vloeroppervlakte:", round(oppervlakte, 2), "m2")
print("Laminaat nodig:", round(nodig, 2), "m2")
print("Aantal pakken:", pakken)
print("Prijs:", round(prijs, 2), "euro")
print("Laminaat over:", round(over, 2), "m2")
