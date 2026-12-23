notes = [12, 15, 9, 18, 11]

print("Mes notes :", notes)
print("Premiere note :", notes[0])
print("Derniere note :", notes[-1])
print("Les trois premieres :", notes[0:3])

notes.append(14)
print("Apres ajout :", notes)
print("Nombre de notes :", len(notes))

print("Note minimale :", min(notes))
print("Note maximale :", max(notes))
moyenne = sum(notes) / len(notes)
print(f"Moyenne : {moyenne:.2f}")
print("Notes triees :", sorted(notes))

bonnes =[n for n in notes if n >= 12]
print("Notes a partir de 12 :", bonnes)