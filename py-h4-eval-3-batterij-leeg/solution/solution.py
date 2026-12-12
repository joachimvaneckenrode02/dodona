verlies = float(input("Verlies per uur: "))
grens = float(input("Grens: "))
lading = 100
uren = 0
while lading >= grens:
    uren = uren + 1
    lading = lading - lading * verlies / 100
    print("Na", uren, "uur:", round(lading, 2), "%")
print("Onder de grens na", uren, "uur.")
