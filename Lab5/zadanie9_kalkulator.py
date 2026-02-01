# zadanie9_kalkulator.py
def dodaj(a: int, b: int) -> int:
    return a + b

def dziel(a: int, b: int) -> float:
    if b == 0:
        raise ValueError("Nie można dzielić przez zero!")
    return a / b