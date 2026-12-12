aantal = int(input("Aantal spelers: "))
scores = []
for i in range(aantal):
    score = int(input("Score: "))
    scores.append(score)
hoogste = scores[0]
laagste = scores[0]
for score in scores:
    if score > hoogste:
        hoogste = score
    if score < laagste:
        laagste = score
print(scores)
print("Hoogste:", hoogste)
print("Laagste:", laagste)
