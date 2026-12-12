vlakken = int(input("Aantal vlakken: "))
som = int(input("Som: "))
worpen = 0
goed = 0
for rood in range(1, vlakken + 1):
    for groen in range(1, vlakken + 1):
        for blauw in range(1, vlakken + 1):
            worpen = worpen + 1
            if rood + groen + blauw == som:
                goed = goed + 1
print("Mogelijke worpen:", worpen)
print("Worpen met de juiste som:", goed)
print("Kans:", round(goed / worpen * 100, 2), "%")
