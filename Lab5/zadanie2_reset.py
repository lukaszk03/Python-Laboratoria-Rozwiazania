# zadanie2_reset.py
from functools import wraps

def korutyna(func):
    @wraps(func)
    def primer(*args, **kwargs):
        gen = func(*args, **kwargs)
        next(gen)
        return gen
    return primer

class ResetKorutyny(Exception):
    pass

@korutyna
def srednia_kroczaca_z_resetem():
    suma = 0.0
    licznik = 0
    while True:
        try:
            nowa_liczba = yield
            suma += nowa_liczba
            licznik += 1
            print(f"Otrzymano: {nowa_liczba}, nowa średnia: {suma / licznik:.2f}")
        except ResetKorutyny:
            print("--- RESETOWANIE KORUTYNY ---")
            suma = 0.0
            licznik = 0

if __name__ == "__main__":
    kalkulator = srednia_kroczaca_z_resetem()
    kalkulator.send(10)
    kalkulator.send(20)
    kalkulator.throw(ResetKorutyny)
    kalkulator.send(5)