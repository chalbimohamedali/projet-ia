import json
import os

FICHIER = "data/contacts.json"

def charger():
    if not os.path.exists(FICHIER):
        return{}
    with open(FICHIER, encoding="utf-8") as fichier:
        return json.load(fichier)

def sauvegarder(contacts):
    with open(FICHIER, "w", encoding="utf-8")as fichier:
        json.dump(contacts, fichier, ensure_ascii=False, indent=2)    