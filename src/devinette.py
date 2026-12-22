secret = 7 
proposition = int(input("Devinez le nombre secret (entre 1 et 10) :"))

while proposition != secret:
    print("Rate, essayez encore.")
    proposition = int(input("Votre proposition : "))
print("Bravo, vous avez trouve !")    