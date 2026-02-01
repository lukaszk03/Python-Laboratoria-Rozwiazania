# cwiczenie4_5_kwargs_unpacking.py
def generuj_raport(**szczegoly):
    for klucz, wartosc in szczegoly.items():
        print(f"{klucz}: {wartosc}")

generuj_raport(status="Aktywny", punkty=150)

dane_pracownika = {"imie": "Jan", "miasto": "Poznań", "stanowisko": "Inżynier"}
print("--- Raport z rozpakowania ---")
generuj_raport(**dane_pracownika)