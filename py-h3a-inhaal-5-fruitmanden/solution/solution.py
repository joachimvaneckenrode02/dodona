appels = int(input("Appels: "))
peren = int(input("Peren: "))
manden = 1
for aantal in range(1, peren + 1):
    if appels % aantal == 0 and peren % aantal == 0:
        manden = aantal
fruit = appels // manden + peren // manden
print("Aantal manden:", manden)
print("Fruit per mand:", fruit)
