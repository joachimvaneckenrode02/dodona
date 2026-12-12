lengte = int(input("Lengte: "))
breedte = int(input("Breedte: "))
tegel = 1
for zijde in range(1, breedte + 1):
    if lengte % zijde == 0 and breedte % zijde == 0:
        tegel = zijde
aantal = (lengte // tegel) * (breedte // tegel)
print("Grootste tegel:", tegel, "cm")
print("Aantal tegels:", aantal)
