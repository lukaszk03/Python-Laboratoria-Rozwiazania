# zadanie5_logi.py
def przygotuj_logi():
    with open("log.txt", "w", encoding="utf-8") as f:
        f.write("INFO:Uruchomiono serwer.\n")
        f.write("ERROR:Nie udało się przetworzyć żądania #123.\n")
        f.write("To jest linia bez formatu.\n")
        f.write("ERROR:Błąd autoryzacji użytkownika 'admin'.\n")

def zlicz_bledy(sciezka_pliku):
    licznik_bledow = 0
    try:
        with open(sciezka_pliku, "r", encoding="utf-8") as plik:
            for linia in plik:
                try:
                    czesci = linia.strip().split(':', 1)
                    if len(czesci) == 2:
                        poziom, wiadomosc = czesci
                        if poziom == "ERROR":
                            licznik_bledow += 1
                except ValueError:
                    continue
    except FileNotFoundError:
        return 0
    return licznik_bledow

if __name__ == "__main__":
    przygotuj_logi()
    wynik = zlicz_bledy("log.txt")
    print(f"Znaleziono błędów: {wynik}")