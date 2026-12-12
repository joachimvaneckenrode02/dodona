aantal = int(input("Aantal artiesten: "))
playlist = []
for i in range(aantal):
    artiest = input("Artiest: ")
    playlist.append(artiest)
print(playlist)
print("Opener:", playlist[0])
print("Afsluiter:", playlist[aantal - 1])
