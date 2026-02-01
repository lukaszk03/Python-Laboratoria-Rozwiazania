# zadanie10_json_write.py
import json

def zapisz_jako_json(dane, sciezka_pliku):
    try:
        with open(sciezka_pliku, "w", encoding="utf-8") as f:
            json.dump(dane, f, indent=4, ensure_ascii=False)
        print("Zapis zakończony sukcesem.")
    except IOError:
        print("Błąd zapisu pliku.")

if __name__ == "__main__":
    moje_dane = {
        "imie": "Mikołaj",
        "ulubiony_kolor": "żółty",
        "hobby": ["programowanie", "szachy"]
    }
    zapisz_jako_json(moje_dane, "dane.json")