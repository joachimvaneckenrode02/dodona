aantal = int(input("Aantal namen: "))
wachtlijst = []
for i in range(aantal):
    naam = input("Naam: ")
    wachtlijst.append(naam)
gezocht = input("Zoek: ")
plaats = 0
for i in range(aantal):
    if wachtlijst[i] == gezocht:
        plaats = i + 1
if plaats == 0:
    print(gezocht, "staat niet op de lijst")
else:
    print(gezocht, "staat op plaats", plaats)
