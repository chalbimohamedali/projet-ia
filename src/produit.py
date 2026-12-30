from dataclasses import dataclass


@dataclass
class Produits:
    nom: str
    prix: float
    stock: int = 0


produits = [
    Produits("Cartable", 45.0, 3),
    Produits("Stylo", 1.2, 50),
    Produits("Calculatrice", 32.0),
    Produits("Cahier", 4.5, 20),
]    
print(produits[0])
print("Nom du deuxieme :", produits[1].nom)

tries = sorted(produits, key=lambda p: p.prix)
for p in tries:
    print(f"{p.nom} : {p.prix} DT (stock : {p.stock})")