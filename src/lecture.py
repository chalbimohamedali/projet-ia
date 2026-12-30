import json


def lire_json(chemin: str):
    try:
        with open(chemin, encoding="utf-8") as fichier:
            return json.load(fichier)
    except FileNotFoundError:
        print(f"Le fichier {chemin} est introuvable.")
        return None
    except json.JSONDecodeError:
        print(f"Le fichietr {chemin} ne contient pas du JSON valide.")
        return None 
    finally:

        print(f"Lecture de {chemin} terminee.")


produits = lire_json("data/produits.json")
print("Produits lus :", len(produits))

absent = lire_json("data/absent.json")
print("Resultat :", absent)

casse = lire_json("data/casse.json")
print("Resumtat :", casse)

   