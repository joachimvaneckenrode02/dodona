seconden = int(input("Seconden: "))
meter = int(input("Meter: "))
uren = seconden // 3600
minuten = seconden % 3600 // 60
rest = seconden % 60
snelheid = (meter / 1000) / (seconden / 3600)
print("Tijd:", uren, "u", minuten, "min", rest, "s")
print("Snelheid:", round(snelheid, 1), "km/u")
