# zadanie6_pickle.py
import pickle

class StanGry:
    def __init__(self, nazwa_gracza, punkty, ekwipunek):
        self.nazwa_gracza = nazwa_gracza
        self.punkty = punkty
        self.ekwipunek = ekwipunek
    
    def __repr__(self):
        return f"Gracz: {self.nazwa_gracza}, PKT: {self.punkty}, EQ: {self.ekwipunek}"

if __name__ == "__main__":
    gra = StanGry("Wiedźmin", 150, ["Miecz", "Eliksir"])
    
    with open("stan_gry.pkl", "wb") as f:
        pickle.dump(gra, f)
    
    with open("stan_gry.pkl", "rb") as f:
        wczytany_stan = pickle.load(f)
    
    print(f"Odtworzony obiekt: {wczytany_stan}")
    print(f"Typ obiektu: {type(wczytany_stan)}")