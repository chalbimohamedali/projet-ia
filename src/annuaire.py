annuaire = {
    "Awa": "22 111 222",
    "Karim":"55 333 444",
}

annuaire["Sami"]= "398 555 666"
print("Annuaire :", annuaire)

nom = input("Quel contact cherchez_vous ?")
numero = annuaire.get(nom, "inconnu")
print(f"Numero de {nom} : {numero}")

a_supprimer = input("Quel contact voulez-vous supprimer ?")
if a_supprimer in annuaire:
    del annuaire[a_supprimer]
    print(a_supprimer, "a ete supprimer.")
else:
    print(a_supprimer,"n'eqt pas dans l'annuaire.")

for nom, numero in annuaire.items():
    print(nom, ":", numero)    