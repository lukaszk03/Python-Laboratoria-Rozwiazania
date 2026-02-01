# zadanie6_test_kalkulator.py
from kalkulator import dodaj

def test_dodawania_liczb_dodatnich():
    assert dodaj(2, 3) == 5

def test_dodawania_liczb_ujemnych():
    assert dodaj(-1, -1) == -2