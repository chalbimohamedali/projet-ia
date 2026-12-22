mot_de_passe = input("Choisissez un mot de passe : ")
valide = True

if len(mot_de_passe) < 8:
    print("Trop court : il faut au moins 8 caracteres.")
    valide = False

contient_chiffre = False
for caractere in mot_de_passe:
    if caractere.isdigit():
        contient_chiffre = True

if not contient_chiffre:
    print("Il manque un chiffre.")
    valide = False 
if valide:
    print("Mot de passe valide !")                