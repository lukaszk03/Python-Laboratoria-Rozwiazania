# zadanie8_csv_write.py
import csv

def zapisz_raport_sprzedazy(sciezka_pliku, dane):
    if not dane:
        print("Brak danych do zapisu.")
        return

    pola = dane[0].keys()
    
    with open(sciezka_pliku, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=pola)
        writer.writeheader()
        writer.writerows(dane)
    print(f"Zapisano raport do {sciezka_pliku}")

if __name__ == "__main__":
    sprzedaz = [
        {"produkt": "Laptop", "sprzedana_ilosc": 5, "przychody": 15000},
        {"produkt": "Myszka", "sprzedana_ilosc": 20, "przychody": 1000}
    ]
    zapisz_raport_sprzedazy("raport.csv", sprzedaz)