montant = float(input("Montant de l'addition : "))
taux = float(input("Taux du pourboire (en %) : "))

pourboire = montant * taux / 100
total = montant + pourboire 

print(f"Pourboire : {pourboire:.2f} DT")
print(f"Total a payer : {total:.2f} DT")
