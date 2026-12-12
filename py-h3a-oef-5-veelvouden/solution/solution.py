onder = int(input("Ondergrens: "))
boven = int(input("Bovengrens: "))
deler = int(input("Getal: "))
aantal = 0
som = 0
for getal in range(onder, boven + 1):
    if getal % deler == 0:
        print(getal)
        aantal = aantal + 1
        som = som + getal
print("Aantal:", aantal)
print("Som:", som)
