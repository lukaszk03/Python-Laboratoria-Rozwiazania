# zadanie11_iteratory.py
class IteratorEkwipunku:
    def __init__(self, przedmioty):
        self._przedmioty = przedmioty
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._index < len(self._przedmioty):
            wynik = self._przedmioty[self._index]
            self._index += 1
            return wynik
        raise StopIteration

class Ekwipunek:
    def __init__(self):
        self.przedmioty = []

    def dodaj(self, przedmiot):
        self.przedmioty.append(przedmiot)

    def __iter__(self):
        return IteratorEkwipunku(self.przedmioty)

if __name__ == "__main__":
    plecak = Ekwipunek()
    plecak.dodaj("Mapa")
    plecak.dodaj("Kompas")
    plecak.dodaj("Latarka")

    print("--- Zawartość plecaka ---")
    for przedmiot in plecak:
        print(f"Mam: {przedmiot}")