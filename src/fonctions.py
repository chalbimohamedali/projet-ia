def est_pair(n):
    "Renvoie True n est pair, sinon False"
    return n % 2 == 0
def moyenne(notes):
    return sum (notes) /len(notes)
def est_palindrome(mot):
    mot = mot.lower()
    return mot == mot[::-1]


print(est_pair(4))
print(est_pair(7))
print(moyenne([12, 15, 9]))
print(est_palindrome("Radar"))
print(est_palindrome("python"))