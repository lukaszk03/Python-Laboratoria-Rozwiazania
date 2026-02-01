# zadanie9_json_read.py
import json

def przygotuj_json():
    dane = {
        "nazwa_hosta": "localhost",
        "port": 8080,
        "debug_mode": True,
        "baza_danych": {
            "uzytkownik": "admin",
            "haslo": "tajne123"
        }
    }
    with open("konfiguracja.json", "w", encoding="utf-8") as f:
        json.dump(dane, f)

def wczytaj_konfiguracje(sciezka_pliku):
    try:
        with open(sciezka_pliku, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        return {}

if __name__ == "__main__":
    przygotuj_json()
    konfig = wczytaj_konfiguracje("konfiguracja.json")
    if konfig:
        user = konfig['baza_danych']['uzytkownik']
        print(f"Użytkownik DB: {user}")