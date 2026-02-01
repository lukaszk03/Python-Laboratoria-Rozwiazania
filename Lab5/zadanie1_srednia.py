# zadanie1_srednia.py
def srednia_kroczaca():
    suma = 0.0
    licznik = 0
    while True:
        nowa_liczba = yield
        if nowa_liczba is None:
            continue
        suma += nowa_liczba
        licznik += 1
        print(f"Otrzymano: {nowa_liczba}, nowa średnia: {suma / licznik:.2f}")

if __name__ == "__main__":
    kalkulator = srednia_kroczaca()
    next(kalkulator)
    kalkulator.send(10)
    kalkulator.send(20)
    kalkulator.send(5)