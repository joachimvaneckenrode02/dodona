aantal = int(input("Aantal getallen: "))
even = 0
for i in range(aantal):
    getal = int(input("Getal: "))
    if getal % 2 == 0:
        even = even + 1
print("Even:", even)
print("Oneven:", aantal - even)
