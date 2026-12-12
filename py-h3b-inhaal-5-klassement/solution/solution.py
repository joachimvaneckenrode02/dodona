aantal = int(input("Aantal deelnemers: "))
namen = []
scores = []
totaal = 0
for i in range(aantal):
    naam = input("Naam: ")
    score = float(input("Score: "))
    namen.append(naam)
    scores.append(score)
    totaal = totaal + score
winnaar = 0
for i in range(aantal):
    if scores[i] > scores[winnaar]:
        winnaar = i
gemiddelde = totaal / aantal
print("Winnaar:", namen[winnaar])
print("Score:", scores[winnaar], "punten")
print("Gemiddelde score:", round(gemiddelde, 2), "punten")
print("Lager dan het gemiddelde:")
for i in range(aantal):
    if scores[i] < gemiddelde:
        print(namen[i])
