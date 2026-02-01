# cwiczenie2_rekurencja.py
def znajdz_wartosc(dane, szukany_klucz):
    for klucz, wartosc in dane.items():
        if klucz == szukany_klucz:
            return wartosc
        
        if isinstance(wartosc, dict):
            wynik = znajdz_wartosc(wartosc, szukany_klucz)
            if wynik is not None:
                return wynik
    return None

konfiguracja = {
    "uzytkownik": "admin",
    "baza_danych": {
        "host": "localhost",
        "port": 5432,
        "credentials": {
            "user": "db_user",
            "password": "secret_password"
        }
    }
}

haslo = znajdz_wartosc(konfiguracja, "password")
print(f"Znalezione hasło: {haslo}")