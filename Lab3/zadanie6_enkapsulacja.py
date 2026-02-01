# zadanie6_enkapsulacja.py
class Gracz:
    def __init__(self, imie, hp):
        self.imie = imie
        self._hp = hp

    @property
    def hp(self):
        return self._hp

    @hp.setter
    def hp(self, nowa_wartosc):
        if nowa_wartosc < 0:
            self._hp = 0
        else:
            self._hp = nowa_wartosc

if __name__ == "__main__":
    g = Gracz("Testowy", 100)
    print(f"Początkowe HP: {g.hp}")
    
    g.hp = -50
    print(f"HP po błędnym przypisaniu: {g.hp}")