# zadanie1_3_gracz.py
class Gracz:
    liczba_graczy = 0

    def __init__(self, imie, hp):
        self.imie = imie
        self.hp = hp
        Gracz.liczba_graczy += 1

    def pokaz_status(self):
        print(f"Gracz: {self.imie}, HP: {self.hp}")

    def otrzymaj_obrazenia(self, ilosc):
        self.hp -= ilosc
        print(f"{self.imie} otrzymał {ilosc} obrażeń. Aktualne HP: {self.hp}")

    def __str__(self):
        return f"Gracz {self.imie} (HP: {self.hp})"

    def __repr__(self):
        return f"Gracz(imie='{self.imie}', hp={self.hp})"

if __name__ == "__main__":
    print(f"Liczba graczy na początku: {Gracz.liczba_graczy}")
    
    gracz1 = Gracz("Aragorn", 100)
    gracz2 = Gracz("Legolas", 80)
    
    gracz1.pokaz_status()
    gracz1.otrzymaj_obrazenia(20)
    print(gracz1)
    print([gracz1])
    
    print(f"Liczba graczy na końcu: {Gracz.liczba_graczy}")