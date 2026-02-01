# zadanie2_wyjatki.py
def przygotuj_plik():
    with open("wiek.txt", "w") as f:
        f.write("25")

def oblicz_rok_urodzenia(sciezka_pliku):
    try:
        plik = open(sciezka_pliku, "r")
        tresc = plik.read()
        plik.close()
        
        wiek = int(tresc)
        rok_urodzenia = 2025 - wiek
        print(f"Rok urodzenia: {rok_urodzenia}")
        
    except FileNotFoundError:
        print("BŁĄD: Nie znaleziono pliku!")
    except ValueError:
        print("BŁĄD: Zawartość pliku nie jest poprawną liczbą!")

if __name__ == "__main__":
    przygotuj_plik()
    print("Test 1 (Poprawny):")
    oblicz_rok_urodzenia("wiek.txt")
    
    print("\nTest 2 (Brak pliku):")
    oblicz_rok_urodzenia("nieistnieje.txt")
    
    with open("wiek.txt", "w") as f:
        f.write("abc")
    print("\nTest 3 (Błędne dane):")
    oblicz_rok_urodzenia("wiek.txt")