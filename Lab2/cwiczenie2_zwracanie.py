# cwiczenie2_zwracanie.py
def rozdziel_imie_nazwisko(imie_i_nazwisko):
    czesci = imie_i_nazwisko.split()
    return czesci[0], czesci[1]

imie, nazwisko = rozdziel_imie_nazwisko("Jan Kowalski")
print(f"Imię: {imie}")
print(f"Nazwisko: {nazwisko}")