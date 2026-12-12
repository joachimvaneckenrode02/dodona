jaar = int(input("Jaartal: "))
if (jaar % 4 == 0 and jaar % 100 != 0) or jaar % 400 == 0:
    print(jaar, "is een schrikkeljaar en telt 366 dagen.")
else:
    print(jaar, "is geen schrikkeljaar en telt 365 dagen.")
