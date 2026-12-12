leeftijd = int(input("Leeftijd: "))
if leeftijd >= 16:
    print("Je mag dit spel kopen.")
else:
    print("Je moet nog", 16 - leeftijd, "jaar wachten.")
