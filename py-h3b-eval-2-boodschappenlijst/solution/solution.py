aantal = int(input("Aantal producten: "))
lijst = []
for i in range(aantal):
    product = input("Product: ")
    lijst.append(product)
print(lijst)
print("Eerste:", lijst[0])
print("Laatste:", lijst[aantal - 1])
