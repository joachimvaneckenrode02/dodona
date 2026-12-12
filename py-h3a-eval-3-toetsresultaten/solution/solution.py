aantal = int(input("Aantal leerlingen: "))
geslaagd = 0
som = 0
for i in range(aantal):
    punten = float(input("Punten: "))
    som = som + punten
    if punten >= 10:
        geslaagd = geslaagd + 1
print("Geslaagd:", geslaagd)
print("Niet geslaagd:", aantal - geslaagd)
print("Gemiddelde:", round(som / aantal, 1))
