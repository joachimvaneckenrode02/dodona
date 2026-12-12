woord = input("Woord: ")
sms = woord[0]
for i in range(1, len(woord)):
    letter = woord[i]
    if letter != "a" and letter != "e" and letter != "i" and letter != "o" and letter != "u":
        sms = sms + letter
print(sms)
