# zadanie7_csv_read.py
import csv

def przygotuj_csv():
    with open("pracownicy.csv", "w", encoding="utf-8") as f:
        f.write("imie,stanowisko,pensja\n")
        f.write("Jan,Programista,8000\n")
        f.write("Anna,Manager,12500\n")
        f.write("Piotr,Tester,nie_liczba\n")

def wczytaj_pracownikow(sciezka_pliku):
    wyniki = []
    try:
        with open(sciezka_pliku, "r", encoding="utf-8", newline="") as f:
            czytnik = csv.DictReader(f)
            for wiersz in czytnik:
                try:
                    wiersz['pensja'] = int(wiersz['pensja'])
                    wyniki.append(wiersz)
                except ValueError:
                    print(f"Ostrzeżenie: Błędna pensja dla {wiersz['imie']}")
    except FileNotFoundError:
        print("Nie znaleziono pliku.")
    return wyniki

if __name__ == "__main__":
    przygotuj_csv()
    lista = wczytaj_pracownikow("pracownicy.csv")
    print("\nPoprawnie wczytani pracownicy:")
    print(lista)