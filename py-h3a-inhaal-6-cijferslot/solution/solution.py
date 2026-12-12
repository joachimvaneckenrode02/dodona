hoogste = int(input("Hoogste cijfer: "))
som = int(input("Som: "))
codes = 0
goed = 0
for eerste in range(hoogste + 1):
    for tweede in range(hoogste + 1):
        for derde in range(hoogste + 1):
            codes = codes + 1
            if eerste + tweede + derde == som:
                goed = goed + 1
print("Mogelijke codes:", codes)
print("Codes met de juiste som:", goed)
print("Aandeel:", round(goed / codes * 100, 2), "%")
