aantal = int(input("Aantal producten: "))
namen = []
prijzen = []
totaal = 0
for i in range(aantal):
    naam = input("Naam: ")
    prijs = float(input("Prijs: "))
    namen.append(naam)
    prijzen.append(prijs)
    totaal = totaal + prijs
duurste = 0
for i in range(aantal):
    if prijzen[i] > prijzen[duurste]:
        duurste = i
gemiddelde = totaal / aantal
print("Duurste product:", namen[duurste])
print("Prijs:", prijzen[duurste], "euro")
print("Gemiddelde prijs:", round(gemiddelde, 2), "euro")
print("Goedkoper dan het gemiddelde:")
for i in range(aantal):
    if prijzen[i] < gemiddelde:
        print(namen[i])
