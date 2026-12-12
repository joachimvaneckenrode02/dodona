laadruimte = int(input("Laadruimte: "))
voertuigen = 0
totaal = 0
lengte = int(input("Lengte: "))
while lengte != 0 and totaal + lengte <= laadruimte:
    voertuigen = voertuigen + 1
    totaal = totaal + lengte
    lengte = int(input("Lengte: "))
print("Voertuigen aan boord:", voertuigen)
print("Totale lengte:", totaal, "dm")
if lengte == 0:
    print("Iedereen kan mee.")
else:
    print("De boot is vol.")
