afbraak = float(input("Afbraak per uur: "))
grens = float(input("Grens: "))
hoeveelheid = 400
uren = 0
while hoeveelheid >= grens:
    uren = uren + 1
    hoeveelheid = hoeveelheid - hoeveelheid * afbraak / 100
    print("Na", uren, "uur:", round(hoeveelheid, 2), "mg")
print("Onder de grens na", uren, "uur.")
