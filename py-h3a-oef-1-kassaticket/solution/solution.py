aantal = int(input("Aantal artikelen: "))
totaal = 0
for i in range(aantal):
    prijs = float(input("Prijs: "))
    totaal = totaal + prijs
print("Totaal:", round(totaal, 2), "euro")
