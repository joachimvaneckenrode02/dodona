dagen = int(input("Aantal dagen: "))
verkoop = []
totaal = 0
for i in range(dagen):
    aantal = int(input("IJsjes: "))
    verkoop.append(aantal)
    totaal = totaal + aantal
gemiddelde = totaal / dagen
boven = 0
for aantal in verkoop:
    if aantal > gemiddelde:
        boven = boven + 1
print("Totaal:", totaal, "ijsjes")
print("Gemiddelde:", round(gemiddelde, 1), "ijsjes")
print("Dagen boven het gemiddelde:", boven)
