aantal = int(input("Aantal dagen: "))
vriesdagen = 0
som = 0
for i in range(aantal):
    temperatuur = float(input("Temperatuur: "))
    som = som + temperatuur
    if temperatuur < 0:
        vriesdagen = vriesdagen + 1
print("Vriesdagen:", vriesdagen)
print("Andere dagen:", aantal - vriesdagen)
print("Gemiddelde:", round(som / aantal, 1))
