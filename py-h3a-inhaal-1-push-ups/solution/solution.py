dagen = int(input("Aantal dagen: "))
aantal = int(input("Startaantal: "))
totaal = 0
for dag in range(1, dagen + 1):
    print("Dag", dag, "-", aantal, "push-ups")
    totaal = totaal + aantal
    aantal = aantal + 3
print("Totaal:", totaal, "push-ups")
