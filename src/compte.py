class CompteBancaire:


    def __init__(self, titulaire: str, solde: float = 0) ->None:
        self.titulaire = titulaire
        self.solde = solde 

    def deposer(self, montant: float) ->None:
        if montant <= 0:
            raise ValueError("Le montant doit etre positif.")
        self.solde += montant

    def retirer(self, montant: float) -> None:
        if montant > self.solde:
            raise ValueError("Solde insuffisant.")
        self.solde -= montant

    def afficher(self) -> None:
        print(f"Compte de {self.titulaire} : {self.solde:.2f} DT")

compte_awa = CompteBancaire("Awa", 100)
compte_sami = CompteBancaire("Sami")

compte_awa.deposer(50)
compte_awa.retirer(30)
compte_awa.afficher()
compte_sami.afficher()

try:
    compte_sami.retirer(20)
except ValueError as erreur:
    print("Operation refusee :", erreur)

compte_sami.afficher()    