aantal = int(input("Aantal metingen: "))
hoogste = 0
laagste = 0
for i in range(aantal):
    temperatuur = float(input("Temperatuur: "))
    if i == 0 or temperatuur > hoogste:
        hoogste = temperatuur
    if i == 0 or temperatuur < laagste:
        laagste = temperatuur
print("Hoogste:", hoogste, "°C")
print("Laagste:", laagste, "°C")
print("Verschil:", round(hoogste - laagste, 1), "°C")
