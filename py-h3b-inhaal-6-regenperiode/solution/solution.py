weer = input("Weer: ")
beste_letter = weer[0]
beste_lengte = 1
lengte = 1
for i in range(1, len(weer)):
    if weer[i] == weer[i - 1]:
        lengte = lengte + 1
    else:
        lengte = 1
    if lengte > beste_lengte:
        beste_lengte = lengte
        beste_letter = weer[i]
print("Weer:", beste_letter)
print("Dagen:", beste_lengte)
