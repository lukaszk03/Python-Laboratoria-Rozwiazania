# zadanie7_test_kalkulator.py
import pytest
from kalkulator import dziel

def test_poprawnego_dzielenia():
    assert dziel(10, 2) == 5

def test_dzielenia_przez_zero_powinno_rzucic_blad():
    with pytest.raises(ValueError):
        dziel(10, 0)