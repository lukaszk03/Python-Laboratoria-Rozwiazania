# zadanie4_ksiazka_kontaktowa.py
kontakty = {}

while True:
    print("\n1. Dodaj kontakt\n2. Wyświetl kontakt\n3. Usuń kontakt\n4. Pokaż wszystko\n5. Koniec")
    wybor = input("Wybierz opcję: ")

    if wybor == "1":
        nazwa = input("Podaj nazwę: ")
        numer = input("Podaj numer: ")
        kontakty[nazwa] = numer
    elif wybor == "2":
        nazwa = input("Podaj nazwę: ")
        if nazwa in kontakty:
            print(f"Numer: {kontakty[nazwa]}")
        else:
            print("Brak kontaktu.")
    elif wybor == "3":
        nazwa = input("Podaj nazwę: ")
        if nazwa in kontakty:
            del kontakty[nazwa]
            print("Usunięto.")
        else:
            print("Brak kontaktu.")
    elif wybor == "4":
        print(kontakty)
    elif wybor == "5":
        break
    else:
        print("Nieznana opcja.")