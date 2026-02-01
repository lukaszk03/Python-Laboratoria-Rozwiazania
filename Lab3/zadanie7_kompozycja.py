# zadanie8_9_zaawansowane.py
class Gracz:
    def __init__(self, imie, hp):
        self.imie = imie
        self.hp = hp

    @staticmethod
    def sprawdz_poprawnosc_imienia(imie):
        return imie and imie[0].isupper()

    def __eq__(self, other):
        if isinstance(other, Gracz):
            return self.imie == other.imie
        return False

class Wojownik(Gracz):
    def __init__(self, imie, hp, sila):
        super().__init__(imie, hp)
        self.sila = sila

    @classmethod
    def stworz_berserkera(cls, imie):
        return cls(imie, hp=80, sila=40)

    def __add__(self, other):
        if isinstance(other, Wojownik):
            nowe_imie = f"{self.imie} i {other.imie}"
            nowe_hp = self.hp + other.hp
            nowa_sila = self.sila + other.sila
            return Wojownik(nowe_imie, nowe_hp, nowa_sila)
        return NotImplemented
    
    def __repr__(self):
        return f"Wojownik({self.imie}, HP={self.hp}, Sila={self.sila})"

if __name__ == "__main__":
    print(f"Czy 'aragorn' poprawne? {Gracz.sprawdz_poprawnosc_imienia('aragorn')}")
    berserker = Wojownik.stworz_berserkera("Olaf")
    print(f"Stworzono berserkera: {berserker}")

    w1 = Wojownik("Gimli", 100, 15)
    w2 = Wojownik("Gloin", 90, 10)
    
    fuzja = w1 + w2
    print(f"Fuzja wojowników: {fuzja}")
    
    g1 = Gracz("A", 100)
    g2 = Gracz("A", 50)
    print(f"Czy gracze są równi? {g1 == g2}")