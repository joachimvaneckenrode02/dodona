maximum = int(input("Maximaal gewicht: "))
personen = 0
totaal = 0
gewicht = int(input("Gewicht: "))
while gewicht != 0 and totaal + gewicht <= maximum:
    personen = personen + 1
    totaal = totaal + gewicht
    gewicht = int(input("Gewicht: "))
print("Personen in de lift:", personen)
print("Totaal gewicht:", totaal, "kg")
if gewicht == 0:
    print("Iedereen kan mee.")
else:
    print("De lift is vol.")
