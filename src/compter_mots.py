with open("data/texte.txt", encoding="utf-8") as fichier:
    texte= fichier.read()

    mots = texte.lower().split()
    print("Nombre total de mots :", len(mots))

    compteur ={}
    for mot in mots:
        compteur[mot] = compteur.get(mot, 0) + 1

    classement = sorted(compteur.items(), key=lambda paire: paire[1], reverse=True)    
    print("Les 5 mots les plus frequentsb:")
    for mot, nombre in classement[:5]:
        print(mot, ":", nombre)