import pytest

from bibliotheque import Bibliotheque, Livre 

def creer_bibliotheque() ->Bibliotheque:
    biblio = Bibliotheque()
    biblio.ajouter(Livre("Le Petit Prince", "Saint-Exupery"))
    return biblio

def test_ajouter_puis_chercher():
    biblio = creer_bibliotheque()
    livre = biblio.chercher("Le Petit Prince")
    assert livre.auteur == "Saint-Exupery"

def test_ajouter_un_doublon_est_refuse():
    biblio = creer_bibliotheque()
    with pytest.raises(ValueError):
        biblio.ajouter(Livre("Le Petit Prince", "Saint-Exupery"))

def test_chercher_un_livre_absent():
    biblio = creer_bibliotheque()
    with pytest.raises(ValueError):
        biblio.chercher("Harry Potter")

def test_empunter_rend_indisponible():
    biblio = creer_bibliotheque()
    biblio.emprunter("Le Petit Prince")
    assert biblio.chercher("Le Petit Prince")
    assert biblio.disponibles() ==[]

def test_emprunter_deux_fois_est_refuse():
    biblio = creer_bibliotheque()
    biblio.emprunter("Le Petit Prince")
    with pytest.raises(ValueError):
        biblio.emprunter("Le Petit Prince")

def test_rendre_rend_disponible():
    biblio = creer_bibliotheque()
    biblio.emprunter("Le Petit Prince")
    biblio.rendre("Le Petit Prince")
    assert biblio.chercher("Le Petit Prince").disponible is True                        
