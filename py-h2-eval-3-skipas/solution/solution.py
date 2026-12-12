leeftijd = int(input("Leeftijd: "))
lid = input("Lid (ja/nee): ")
prijs = 47.5
if leeftijd < 6 or leeftijd >= 75:
    print("Dagpas: gratis")
elif lid == "ja" and leeftijd < 18:
    print("Dagpas:", round(prijs * 0.5, 2), "euro")
elif lid == "ja":
    print("Dagpas:", round(prijs * 0.9, 2), "euro")
else:
    print("Dagpas:", prijs, "euro")
