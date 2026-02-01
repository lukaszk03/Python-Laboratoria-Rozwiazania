# cwiczenie6_samogloski.py
slowo = input("Podaj słowo: ").lower()
licznik = 0
samogloski = "aeiouy"

for litera in slowo:
    if litera in samogloski:
        licznik += 1

print(f"Liczba samogłosek: {licznik}")