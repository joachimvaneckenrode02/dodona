weken = int(input("Aantal weken: "))
bedrag = int(input("Startbedrag: "))
totaal = 0
for week in range(1, weken + 1):
    print("Week", week, "-", bedrag, "euro")
    totaal = totaal + bedrag
    bedrag = bedrag + 2
print("Totaal:", totaal, "euro")
