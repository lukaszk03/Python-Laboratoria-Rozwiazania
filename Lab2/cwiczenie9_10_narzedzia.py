# cwiczenie9_10_narzedzia.py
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

if __name__ == "__main__":
    @mierz_czas
    def test():
        time.sleep(0.1)
    test()