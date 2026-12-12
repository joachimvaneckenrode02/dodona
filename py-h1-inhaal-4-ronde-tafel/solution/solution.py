import math

diameter = float(input("Diameter: "))
straal = diameter / 2
oppervlakte = math.pi * straal ** 2
omtrek = math.pi * diameter
stoelen = math.floor(omtrek / 0.6)
print("Oppervlakte:", round(oppervlakte, 2), "m2")
print("Omtrek:", round(omtrek, 2), "m")
print("Aantal stoelen:", stoelen)
