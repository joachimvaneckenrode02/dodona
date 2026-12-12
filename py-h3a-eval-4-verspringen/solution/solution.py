pogingen = int(input("Aantal pogingen: "))
beste = 0
beste_poging = 0
for poging in range(1, pogingen + 1):
    afstand = float(input("Afstand: "))
    if afstand > beste:
        beste = afstand
        beste_poging = poging
print("Beste sprong:", beste, "m")
print("Poging:", beste_poging)
