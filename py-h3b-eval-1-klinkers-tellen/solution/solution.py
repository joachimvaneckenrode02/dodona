woord = input("Woord: ")
klinkers = 0
for letter in woord:
    if letter == "a" or letter == "e" or letter == "i" or letter == "o" or letter == "u":
        klinkers = klinkers + 1
print("Klinkers:", klinkers)
print("Medeklinkers:", len(woord) - klinkers)
