aantal = int(input("Aantal atleten: "))
hoogtes = []
for i in range(aantal):
    hoogte = int(input("Hoogte: "))
    hoogtes.append(hoogte)
lat = int(input("Kwalificatiehoogte: "))
finale = []
for hoogte in hoogtes:
    if hoogte >= lat:
        finale.append(hoogte)
print(finale)
print("Aantal finalisten:", len(finale))
