dna = input("DNA: ")
beste_letter = dna[0]
beste_lengte = 1
lengte = 1
for i in range(1, len(dna)):
    if dna[i] == dna[i - 1]:
        lengte = lengte + 1
    else:
        lengte = 1
    if lengte > beste_lengte:
        beste_lengte = lengte
        beste_letter = dna[i]
print("Letter:", beste_letter)
print("Lengte:", beste_lengte)
