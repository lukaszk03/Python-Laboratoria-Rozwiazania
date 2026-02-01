# cwiczenie4_inwestycja.py
kwota = 1000
cel = 2000
oprocentowanie = 0.05
lata = 0

while kwota < cel:
    kwota += kwota * oprocentowanie
    lata += 1

print(f"Cel osiągnięto po {lata} latach. Kwota: {kwota:.2f}")