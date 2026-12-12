rood = float(input("Rood: "))
geel = float(input("Geel: "))
blauw = float(input("Blauw: "))
if rood > geel and rood > blauw:
    eerste = "Rood"
    hoogste = rood
    if geel > blauw:
        tweede = "Geel"
        derde = "Blauw"
        laagste = blauw
    else:
        tweede = "Blauw"
        derde = "Geel"
        laagste = geel
elif geel > rood and geel > blauw:
    eerste = "Geel"
    hoogste = geel
    if rood > blauw:
        tweede = "Rood"
        derde = "Blauw"
        laagste = blauw
    else:
        tweede = "Blauw"
        derde = "Rood"
        laagste = rood
else:
    eerste = "Blauw"
    hoogste = blauw
    if rood > geel:
        tweede = "Rood"
        derde = "Geel"
        laagste = geel
    else:
        tweede = "Geel"
        derde = "Rood"
        laagste = rood
print("Plaats 1:", eerste)
print("Plaats 2:", tweede)
print("Plaats 3:", derde)
print("Verschil:", round(hoogste - laagste, 2), "punten")
