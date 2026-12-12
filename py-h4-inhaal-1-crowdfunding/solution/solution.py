doel = int(input("Doelbedrag: "))
per_dag = int(input("Per dag: "))
ingezameld = 0
dagen = 0
while ingezameld < doel:
    dagen = dagen + 1
    ingezameld = ingezameld + per_dag
    print("Dag", dagen, "-", ingezameld, "euro")
print("Aantal dagen:", dagen)
