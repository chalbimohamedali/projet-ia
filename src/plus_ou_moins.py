import random

def tirer_nombre(maxi=100):
    return random.randint(1, maxi)

def demander_nombre():
 while True:
    saisie = input("Votre proposition : ")
    if saisie.isdigit():
        return int(saisie)
    print("Merci de saisir un nombre entier")
def jouer():
   secret = tirer_nombre()
   essais = 0
   print("j'ai choisi un nombre entre 1 et 100.A vous de jouer !")
   while True:
      essai = demander_nombre()
      essais += 1
      if essai < secret:
         print("Plus !")
      elif essai > secret:
         print("Moins !")
      else:
         print(f"Gagne en {essais} essais !")
         break 

jouer()