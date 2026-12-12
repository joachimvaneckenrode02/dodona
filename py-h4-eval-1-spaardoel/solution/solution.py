doel = int(input("Doelbedrag: "))
per_week = int(input("Per week: "))
gespaard = 0
weken = 0
while gespaard < doel:
    weken = weken + 1
    gespaard = gespaard + per_week
    print("Week", weken, "-", gespaard, "euro")
print("Aantal weken:", weken)
