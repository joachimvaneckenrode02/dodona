dagen = int(input("Aantal dagen: "))
stappen = []
totaal = 0
for i in range(dagen):
    aantal = int(input("Stappen: "))
    stappen.append(aantal)
    totaal = totaal + aantal
gemiddelde = totaal / dagen
boven = 0
for aantal in stappen:
    if aantal > gemiddelde:
        boven = boven + 1
print("Totaal:", totaal, "stappen")
print("Gemiddelde:", round(gemiddelde, 1), "stappen")
print("Dagen boven het gemiddelde:", boven)
