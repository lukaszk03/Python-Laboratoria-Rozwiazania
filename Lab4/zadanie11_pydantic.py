# zadanie11_pydantic.py
import json
from pydantic import BaseModel, ValidationError
from typing import List

class SpecyfikacjaModel(BaseModel):
    procesor: str
    ram_gb: int

class ProduktModel(BaseModel):
    nazwa_produktu: str
    id_produktu: str
    cena: float
    dostepny: bool
    tagi: List[str]
    specyfikacja: SpecyfikacjaModel

def przygotuj_plik_produktu():
    produkt = {
        "nazwa_produktu": "Smartfon XYZ",
        "id_produktu": "prod-12345",
        "cena": "1999.99",
        "dostepny": True,
        "tagi": ["elektronika", "nowość"],
        "specyfikacja": {
            "procesor": "SuperChip 1000",
            "ram_gb": 8
        }
    }
    with open("produkt.json", "w", encoding="utf-8") as f:
        json.dump(produkt, f)

def wczytaj_i_waliduj_produkt(sciezka):
    try:
        with open(sciezka, "r", encoding="utf-8") as f:
            dane_raw = json.load(f)
        
        # Pydantic V1/V2 kompatybilność (zgodnie z PDF używamy parse_obj)
        obiekt = ProduktModel.parse_obj(dane_raw)
        return obiekt
        
    except (FileNotFoundError, json.JSONDecodeError, ValidationError) as e:
        print(f"Błąd: {e}")
        return None

if __name__ == "__main__":
    przygotuj_plik_produktu()
    produkt = wczytaj_i_waliduj_produkt("produkt.json")
    
    if produkt:
        print(f"Produkt: {produkt.nazwa_produktu}")
        print(f"Procesor: {produkt.specyfikacja.procesor}")
        print(f"Cena (float): {produkt.cena}")