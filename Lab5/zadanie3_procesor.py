# zadanie3_procesor.py
from functools import wraps

def korutyna(func):
    @wraps(func)
    def primer(*args, **kwargs):
        gen = func(*args, **kwargs)
        next(gen)
        return gen
    return primer

class ResetProcesora(Exception):
    pass

@korutyna
def procesor_polecen():
    dane = []
    print("-- Procesor poleceń gotowy. --")
    while True:
        try:
            polecenie = yield
            czesci = polecenie.strip().split(':', 1)
            akcja = czesci[0].upper()
            wartosc = czesci[1] if len(czesci) > 1 else None

            if akcja == 'DODAJ':
                dane.append(wartosc)
                print(f"DODANO: '{wartosc}'")
            elif akcja == 'USUN':
                if wartosc in dane:
                    dane.remove(wartosc)
                    print(f"USUNIĘTO: '{wartosc}'")
                else:
                    print(f"BŁĄD: Nie można usunąć, brak '{wartosc}'")
            elif akcja == 'POKAZ':
                print(f"AKTUALNE DANE: {dane}")
            else:
                 print(f"BŁĄD: Nieznana akcja '{akcja}'")
        except ResetProcesora:
            print("--- RESETOWANIE PROCESORA ---")
            dane = []

if __name__ == "__main__":
    procesor = procesor_polecen()
    procesor.send("DODAJ:jabłko")
    procesor.send("DODAJ:banan")
    procesor.send("POKAZ")
    procesor.send("USUN:jabłko")
    procesor.throw(ResetProcesora)
    procesor.send("POKAZ")