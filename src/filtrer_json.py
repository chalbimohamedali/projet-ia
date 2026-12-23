import json

with open("data/produits.json", encoding="utf-8") as fichier:
    produits = json.load(fichier)

print("Nombre de produit :", len(produits))
print("Premier produit :", produits[0]["nom"])

seuil = float(input("prix maximum :"))
pas_chers = [p for p in produits if p["prix"] < seuil]

for p in pas_chers:
    print(p["nom"], ":", p["prix"], "DT") 

with open("data/pas_chers.json", "w", encoding="utf-8") as fichier:
    json.dump(pas_chers, fichier, ensure_ascii=False, indent=2 )

print(len(pas_chers),"produits enregistres dans data/pas_chers.json")