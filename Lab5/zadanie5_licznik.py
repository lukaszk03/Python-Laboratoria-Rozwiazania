# zadanie5_licznik.py
class LicznikJednorazowy:
    def __init__(self, max_val):
        self.max = max_val
        self.n = 0
        
    def __iter__(self):
        return self
        
    def __next__(self):
        if self.n < self.max:
            wynik = self.n
            self.n += 1
            return wynik
        else:
            raise StopIteration

if __name__ == "__main__":
    licznik = LicznikJednorazowy(3)
    print("Pierwsza próba iteracji:")
    for liczba in licznik:
        print(f"{liczba}")
    print("\nDruga próba iteracji (na tym samym obiekcie):")
    for liczba in licznik:
        print(f"{liczba}")