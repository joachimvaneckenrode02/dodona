personen = int(input("Gezinsleden: "))
verbruik = int(input("Verbruik: "))
basis = personen * 30
if verbruik <= basis:
    prijs = verbruik * 2.2
elif verbruik <= 2 * basis:
    prijs = basis * 2.2 + (verbruik - basis) * 4.4
else:
    prijs = basis * 2.2 + basis * 4.4 + (verbruik - 2 * basis) * 6.6
print("Te betalen:", round(45 + prijs, 2), "euro")
