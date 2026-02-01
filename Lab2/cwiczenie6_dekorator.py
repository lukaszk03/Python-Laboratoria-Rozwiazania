# cwiczenie6_dekorator.py
import time
import functools

def mierz_czas(funkcja):
    @functools.wraps(funkcja)
    def wrapper(*args, **kwargs):
        start = time.time()
        wynik = funkcja(*args, **kwargs)
        koniec = time.time()
        print(f"Czas wykonania: {koniec - start:.5f} s")
        return wynik
    return wrapper

@mierz_czas
def dluga_operacja():
    time.sleep(1)
    print("Operacja zakończona")

dluga_operacja()