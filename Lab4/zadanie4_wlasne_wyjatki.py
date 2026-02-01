# zadanie4_wlasne_wyjatki.py
class NiepoprawnaIloscProduktuError(ValueError):
    pass

def dodaj_do_koszyka(produkt, ilosc):
    if ilosc <= 0:
        raise NiepoprawnaIloscProduktuError("Ilość produktów musi być dodatnia!")
    print(f"Dodano do koszyka: {produkt}, ilość: {ilosc}")

if __name__ == "__main__":
    print("Próba 1:")
    try:
        dodaj_do_koszyka("Jabłka", 5)
    except NiepoprawnaIloscProduktuError as e:
        print(f"Błąd: {e}")

    print("\nPróba 2:")
    try:
        dodaj_do_koszyka("Chleb", -2)
    except NiepoprawnaIloscProduktuError as e:
        print(f"ZŁAPANO WŁASNY WYJĄTEK: {e}")