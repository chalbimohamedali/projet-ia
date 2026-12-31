import pytest 

from fonctions import est_pair, moyenne, est_palindrome



def test_est_paire():
    assert est_pair(4) is True
    assert est_pair(7) is False 

def test_moyenne():
    assert moyenne([12, 15, 9]) == 12.0

def test_palindrome():
    assert est_palindrome("Radar") is True
    assert est_palindrome("Python") is False

def test_moyenne_liste_vide():
    with pytest.raises(ZeroDivisionError):
        moyenne([])            