aantal = int(input("Aantal stations: "))
laagste = 0
station = 0
for nummer in range(1, aantal + 1):
    prijs = float(input("Prijs: "))
    if nummer == 1 or prijs < laagste:
        laagste = prijs
        station = nummer
print("Laagste prijs:", laagste, "euro")
print("Station:", station)
