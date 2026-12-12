personen = int(input("Gezinsleden: "))
afval = int(input("Afval: "))
basis = personen * 50
if afval <= basis:
    prijs = afval * 0.15
elif afval <= 2 * basis:
    prijs = basis * 0.15 + (afval - basis) * 0.3
else:
    prijs = basis * 0.15 + basis * 0.3 + (afval - 2 * basis) * 0.6
print("Te betalen:", round(30 + prijs, 2), "euro")
