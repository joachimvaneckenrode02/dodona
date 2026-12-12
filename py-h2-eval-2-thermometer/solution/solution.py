temperatuur = float(input("Temperatuur: "))
if temperatuur < 0:
    print("Het vriest.")
elif temperatuur < 15:
    print("Het is koud.")
elif temperatuur < 25:
    print("Het is aangenaam.")
else:
    print("Het is warm.")
