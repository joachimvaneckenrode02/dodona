batterij = float(input("Batterij: "))
if batterij < 10:
    print("Laad dringend op!")
elif batterij < 40:
    print("Batterij bijna leeg.")
elif batterij < 90:
    print("Batterij in orde.")
else:
    print("Batterij vol.")
