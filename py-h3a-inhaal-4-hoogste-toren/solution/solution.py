teams = int(input("Aantal teams: "))
hoogste = 0
beste_team = 0
for team in range(1, teams + 1):
    hoogte = float(input("Hoogte: "))
    if hoogte > hoogste:
        hoogste = hoogte
        beste_team = team
print("Hoogste toren:", hoogste, "cm")
print("Team:", beste_team)
