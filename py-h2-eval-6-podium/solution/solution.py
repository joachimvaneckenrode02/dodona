arno = float(input("Arno: "))
bram = float(input("Bram: "))
cas = float(input("Cas: "))
if arno < bram and arno < cas:
    goud = "Arno"
    snelste = arno
    if bram < cas:
        zilver = "Bram"
        brons = "Cas"
        traagste = cas
    else:
        zilver = "Cas"
        brons = "Bram"
        traagste = bram
elif bram < arno and bram < cas:
    goud = "Bram"
    snelste = bram
    if arno < cas:
        zilver = "Arno"
        brons = "Cas"
        traagste = cas
    else:
        zilver = "Cas"
        brons = "Arno"
        traagste = arno
else:
    goud = "Cas"
    snelste = cas
    if arno < bram:
        zilver = "Arno"
        brons = "Bram"
        traagste = bram
    else:
        zilver = "Bram"
        brons = "Arno"
        traagste = arno
print("Goud:", goud)
print("Zilver:", zilver)
print("Brons:", brons)
print("Verschil:", round(traagste - snelste, 2), "s")
