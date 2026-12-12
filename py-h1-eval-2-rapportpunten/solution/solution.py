t1 = float(input("Toets 1: "))
t2 = float(input("Toets 2: "))
t3 = float(input("Toets 3: "))
gemiddelde = (t1 + t2 + t3) / 3
procent = gemiddelde / 20 * 100
print("Gemiddelde:", round(gemiddelde, 1), "op 20")
print("Percentage:", round(procent, 1), "%")
