eerste = int(input("Eerste tram: "))
tussentijd = int(input("Tussentijd: "))
aantal = 0
for minuut in range(eerste, 60, tussentijd):
    print("Vertrek om", minuut, "min")
    aantal = aantal + 1
print("Aantal trams:", aantal)
