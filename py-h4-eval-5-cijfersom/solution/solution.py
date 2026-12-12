getal = int(input("Getal: "))
stappen = 0
while getal > 9:
    rest = getal
    som = 0
    while rest > 0:
        som = som + rest % 10
        rest = rest // 10
    print(getal, "->", som)
    getal = som
    stappen = stappen + 1
print("Eindcijfer:", getal)
print("Aantal stappen:", stappen)
