# zadanie4_5_dziedziczenie.py
class Gracz:
    def __init__(self, imie, hp):
        self.imie = imie
        self.hp = hp
    
    def przedstaw_sie(self):
        print(f"Jestem Graczem {self.imie}.")

class Wojownik(Gracz):
    def __init__(self, imie, hp, sila):
        super().__init__(imie, hp)
        self.sila = sila

    def __str__(self):
        return f"Wojownik {self.imie} (HP: {self.hp}, Siła: {self.sila})"
    
    def atak(self):
        print(f"{self.imie} atakuje z siłą {self.sila}!")

    def przedstaw_sie(self):
        print(f"Jestem Wojownikiem {self.imie}, silnym na {self.sila}!")

class Mag(Gracz):
    def __init__(self, imie, hp, mana):
        super().__init__(imie, hp)
        self.mana = mana

    def przedstaw_sie(self):
        print(f"Jestem Magiem {self.imie}, mam {self.mana} many.")

if __name__ == "__main__":
    druzyna = [
        Gracz("Anonim", 50),
        Wojownik("Conan", 120, 15),
        Mag("Gandalf", 60, 200)
    ]

    print("--- Drużyna się przedstawia ---")
    for postac in druzyna:
        postac.przedstaw_sie()