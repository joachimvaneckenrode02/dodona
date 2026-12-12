woord = input("Woord: ")
resultaat = ""
for i in range(len(woord) - 1):
    letter = woord[i]
    if letter == "a" or letter == "e" or letter == "i" or letter == "o" or letter == "u":
        resultaat = resultaat + "*"
    else:
        resultaat = resultaat + letter
resultaat = resultaat + woord[len(woord) - 1]
print(resultaat)
