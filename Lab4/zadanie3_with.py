# zadanie3_with.py
with open("dziennik_with.txt", "w") as plik:
    plik.write("Pierwszy wpis z with.\n")
    plik.write("Druga linia.\n")

with open("dziennik_with.txt", "r") as plik:
    print("--- Odczyt 1 ---")
    print(plik.read())

with open("dziennik_with.txt", "a") as plik:
    plik.write("Trzecia linia dopisana.\n")

with open("dziennik_with.txt", "r") as plik:
    print("--- Odczyt końcowy ---")
    print(plik.read())