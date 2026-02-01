# zadanie1_oceny.py
punkty = int(input("Podaj liczbę punktów (0-100): "))

if punkty <= 50:
    print("Ocena: 2.0")
elif punkty <= 60:
    print("Ocena: 3.0")
elif punkty <= 70:
    print("Ocena: 3.5")
elif punkty <= 80:
    print("Ocena: 4.0")
elif punkty <= 90:
    print("Ocena: 4.5")
else:
    print("Ocena: 5.0")