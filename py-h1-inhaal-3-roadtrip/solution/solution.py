minuten = int(input("Minuten: "))
km = int(input("Kilometer: "))
dagen = minuten // 1440
uren = minuten % 1440 // 60
rest = minuten % 60
snelheid = km / (minuten / 60)
print("Rijtijd:", dagen, "d", uren, "u", rest, "min")
print("Snelheid:", round(snelheid, 1), "km/u")
