# zadanie1_podstawy.py
plik = open("dziennik.txt", "w")
plik.write("Pierwszy wpis.\n")
plik.write("Wszystko działa.\n")
plik.close()

if __name__ == "__main__":
    plik = open("dziennik.txt", "r")
    zawartosc = plik.read()
    print("--- Po zapisie ---")
    print(zawartosc)
    plik.close()

    plik = open("dziennik.txt", "a")
    plik.write("Dodaję kolejną linię.\n")
    plik.close()

    plik = open("dziennik.txt", "r")
    zawartosc_po_edycji = plik.read()
    print("--- Po dopisaniu ---")
    print(zawartosc_po_edycji)
    plik.close()