getal = int(input("Getal: "))
stappen = 0
while getal > 9:
    rest = getal
    product = 1
    while rest > 0:
        product = product * (rest % 10)
        rest = rest // 10
    print(getal, "->", product)
    getal = product
    stappen = stappen + 1
print("Eindcijfer:", getal)
print("Aantal stappen:", stappen)
