# zadanie3_analizator_tagow.py
tekst = input("Podaj tagi oddzielone przecinkami: ")
tagi_surowe = tekst.split(",")
tagi_czyste = []

for tag in tagi_surowe:
    tagi_czyste.append(tag.strip())

unikalne_tagi = sorted(set(tagi_czyste))

print(f"Liczba wszystkich tagów: {len(tagi_czyste)}")
print(f"Liczba unikalnych tagów: {len(unikalne_tagi)}")
print("Unikalne tagi:", unikalne_tagi)