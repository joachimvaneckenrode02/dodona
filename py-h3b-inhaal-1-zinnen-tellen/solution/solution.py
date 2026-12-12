tekst = input("Tekst: ")
zinnen = 0
for teken in tekst:
    if teken == "." or teken == "!" or teken == "?":
        zinnen = zinnen + 1
print("Zinnen:", zinnen)
print("Andere tekens:", len(tekst) - zinnen)
