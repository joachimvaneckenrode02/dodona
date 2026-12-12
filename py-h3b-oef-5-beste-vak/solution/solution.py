aantal = int(input("Aantal vakken: "))
vakken = []
procenten = []
for i in range(aantal):
    vak = input("Vak: ")
    procent = float(input("Percentage: "))
    vakken.append(vak)
    procenten.append(procent)
beste = 0
tekorten = 0
for i in range(aantal):
    if procenten[i] > procenten[beste]:
        beste = i
    if procenten[i] < 50:
        tekorten = tekorten + 1
print(vakken)
print(procenten)
print("Beste vak:", vakken[beste])
print("Aantal tekorten:", tekorten)
