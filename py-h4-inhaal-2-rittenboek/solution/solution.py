aantal = 0
totaal = 0
afstand = float(input("Afstand: "))
while afstand != 0:
    aantal = aantal + 1
    totaal = totaal + afstand
    afstand = float(input("Afstand: "))
print("Aantal ritten:", aantal)
print("Totaal:", round(totaal, 2), "km")
