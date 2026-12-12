schuld = float(input("Bedrag: "))
jaarinterest = float(input("Jaarinterest: "))
afbetaling = float(input("Afbetaling: "))
maanden = 0
totale_interest = 0
laatste = 0
while schuld > 0:
    maanden = maanden + 1
    interest = schuld * jaarinterest / 100 / 12
    totale_interest = totale_interest + interest
    schuld = schuld + interest
    if schuld < afbetaling:
        laatste = schuld
    else:
        laatste = afbetaling
    schuld = schuld - laatste
print("Aantal maanden:", maanden)
print("Totale interest:", round(totale_interest, 2), "euro")
print("Laatste afbetaling:", round(laatste, 2), "euro")
