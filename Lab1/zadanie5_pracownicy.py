# zadanie5_pracownicy.py
baza_danych = [
    {"imie": "Anna", "stanowisko": "Specjalista", "pensja": 4500},
    {"imie": "Piotr", "stanowisko": "Manager", "pensja": 8000},
    {"imie": "Zofia", "stanowisko": "Specjalista", "pensja": 5200},
    {"imie": "Krzysztof", "stanowisko": "Stażysta", "pensja": 2500}
]

suma_pensji = 0
max_pensja = 0
najbogatszy = None
specjalisci = []

for pracownik in baza_danych:
    suma_pensji += pracownik["pensja"]
    
    if pracownik["pensja"] > max_pensja:
        max_pensja = pracownik["pensja"]
        najbogatszy = pracownik
    
    if pracownik["stanowisko"] == "Specjalista":
        specjalisci.append(pracownik["imie"])

srednia = suma_pensji / len(baza_danych)

print(f"Średnia pensja: {srednia}")
print(f"Najlepiej zarabia: {najbogatszy['imie']} ({najbogatszy['pensja']})")
print(f"Specjaliści: {specjalisci}")