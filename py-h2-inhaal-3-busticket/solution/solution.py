leeftijd = int(input("Leeftijd: "))
kaart = input("Klantenkaart (ja/nee): ")
prijs = 3.5
if leeftijd < 12 or leeftijd >= 65:
    print("Ticket: gratis")
elif kaart == "ja" and leeftijd < 26:
    print("Ticket:", round(prijs * 0.5, 2), "euro")
elif kaart == "ja":
    print("Ticket:", round(prijs * 0.8, 2), "euro")
else:
    print("Ticket:", prijs, "euro")
