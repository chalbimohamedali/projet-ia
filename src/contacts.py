from stockage import charger, sauvegarder

contacts = charger()
print(len(contacts), "contact(s) charge(s).")

while True:
    print()
    print("1. Ajouter 2. Chercher 3. Supprimer 4. Lister 5. Quitter")
    choix = input("Nom :")
    if choix =="1":
        nom = input("Nom:")
        numero = input("Numero :")
        contacts[nom] = numero
        sauvegarder(contacts) 
        print(nom,"ajoute.")
    elif choix =="2":
     nom =input("Nom a chercher :")
     print(contacts.get(nom, "Contact introuvable."))
    elif choix == "3":
     nom = input("Nom a supprimer :")
     if nom in contacts:
          del contacts[nom]
          sauvegarder (contacts)
          print(nom, "supprime.")
     else:
       print("Contact introuvable.")
    elif choix =="4":
      for nom, numero in contacts.items():
       print(nom, ":", numero)
    elif choix == "5":
       print("Au revoir!")
       break
    else:
       print("Choix invalide")

