# cwiczenie3_kategorie_wiekowe.py
wiek = int(input("Podaj swój wiek: "))

if wiek < 13:
    print("Dziecko")
elif wiek <= 17:
    print("Nastolatek")
elif wiek <= 64:
    print("Dorosły")
else:
    print("Senior")