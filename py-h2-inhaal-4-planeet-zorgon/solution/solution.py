jaar = int(input("Jaartal: "))
if (jaar % 5 == 0 and jaar % 50 != 0) or jaar % 250 == 0:
    print(jaar, "is een lang jaar en telt 421 dagen.")
else:
    print(jaar, "is geen lang jaar en telt 420 dagen.")
