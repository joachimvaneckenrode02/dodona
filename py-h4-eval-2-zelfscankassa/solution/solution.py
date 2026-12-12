aantal = 0
totaal = 0
prijs = float(input("Prijs: "))
while prijs != 0:
    aantal = aantal + 1
    totaal = totaal + prijs
    prijs = float(input("Prijs: "))
print("Aantal artikelen:", aantal)
print("Totaal:", round(totaal, 2), "euro")
