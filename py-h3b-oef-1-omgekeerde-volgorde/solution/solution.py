aantal = int(input("Aantal lopers: "))
lopers = []
for i in range(aantal):
    naam = input("Naam: ")
    lopers.append(naam)
for i in range(aantal - 1, -1, -1):
    print(lopers[i])
