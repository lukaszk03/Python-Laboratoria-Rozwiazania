# cwiczenie8_lista_zakupow.py
lista_zakupow = []

while True:
    produkt = input("Podaj produkt (lub wpisz 'koniec'): ")
    if produkt == "koniec":
        break
    lista_zakupow.append(produkt)

print("Twoja lista zakupów:", lista_zakupow)