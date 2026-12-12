saldo = float(input("Startbedrag: "))
jaarinterest = float(input("Jaarinterest: "))
opname = float(input("Opname: "))
maanden = 0
totale_interest = 0
laatste = 0
while saldo > 0:
    maanden = maanden + 1
    interest = saldo * jaarinterest / 100 / 12
    totale_interest = totale_interest + interest
    saldo = saldo + interest
    if saldo < opname:
        laatste = saldo
    else:
        laatste = opname
    saldo = saldo - laatste
print("Aantal maanden:", maanden)
print("Totale interest:", round(totale_interest, 2), "euro")
print("Laatste opname:", round(laatste, 2), "euro")
