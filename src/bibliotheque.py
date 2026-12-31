from dataclasses import dataclass

@dataclass
class Livre:
    titre: str
    auteur: str
    disponible: bool = True

class Bibliotheque:
    def __init__(self) ->None:
        self.livres: dict[str, Livre] = {}

    def ajouter(self, livre: Livre)-> None:
        if livre.titre in self.livres:
            raise ValueError(f" {livre.titre} est deja dans la bibliotheque.")
        self.livres[livre.titre] = livre

    def chercher(self, titre: str) -> Livre:
        if titre not in self.livres:
            raise ValueError(f" {titre} est introuvable.")
        return self.livres[titre]

    def emprunter(self, titre: str) -> None:
        livre = self.chercher(titre)
        if not livre.disponible:
            raise ValueError(f" {titre} est deja emprunte.")
        livre.disponible = False

    def rendre(self, titre: str) ->None:
        livre = self.chercher(titre)
        livre.disponible = True

    def disponibles (self) ->list[Livre]:
        return [livre for livre in self.livres.values()if livre.disponible]

if __name__== "__main__":
    biblio = Bibliotheque()
    biblio.ajouter(Livre("Le Petit Prince", "Saint-Exupery"))
    biblio.ajouter(Livre("Les MIserables", "Victor Hugo"))
    biblio.emprunter("Le Petit Prince")
    print("Disponibles:", [livre.titre for livre in biblio.disponibles()])
        
    try: 
     biblio.emprunter("Le Petit Prince")
    except ValueError as erreur:
     print("Refuse :", erreur)

    try:
     biblio.chercher("Harry Potter")
    except ValueError as erreur:
     print("Erreur :", erreur)    
                             