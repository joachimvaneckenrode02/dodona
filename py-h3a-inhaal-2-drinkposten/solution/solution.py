eerste = int(input("Eerste post: "))
afstand = int(input("Tussenafstand: "))
aantal = 0
for km in range(eerste, 43, afstand):
    print("Drinkpost op km", km)
    aantal = aantal + 1
print("Aantal drinkposten:", aantal)
